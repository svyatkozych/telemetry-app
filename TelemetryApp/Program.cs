using System.Text;
using System.Text.Json;
using RabbitMQ.Client;

// ВСТАВ СВІЙ URL ВІД CLOUDAMQP
var cloudAmqpUrl = "amqps://bevsbzsb:kvux7-EvEoNxz9ZcpO_2Dj8A8HM0lalC@duck.lmq.cloudamqp.com/bevsbzsb";

var factory = new ConnectionFactory { Uri = new Uri(cloudAmqpUrl) };
using var connection = await factory.CreateConnectionAsync();
using var channel = await connection.CreateChannelAsync();

await channel.QueueDeclareAsync(queue: "telemetry_queue", durable: false, exclusive: false, autoDelete: false, arguments: null);

Console.WriteLine("🇨🇳 Генератор Шанхай (Гран-прі Китаю) запущено!");

// Профіль траси (1 Tick = 100 мілісекунд)
var shanghaiProfile = new[]
{
    new { Name = "Стартова пряма", Ticks = 30, TargetSpeed = 310.0, TargetTemp = 90.0 },
    new { Name = "Т1-Т4 (Равлик - Перегрів)", Ticks = 50, TargetSpeed = 80.0, TargetTemp = 108.0 },
    new { Name = "Сектор 2 (Швидкі повороти)", Ticks = 80, TargetSpeed = 250.0, TargetTemp = 102.0 },
    new { Name = "Довга задня пряма (DRS - Охолодження)", Ticks = 70, TargetSpeed = 345.0, TargetTemp = 85.0 },
    new { Name = "Т14 (Жорстке гальмування у шпильці)", Ticks = 25, TargetSpeed = 65.0, TargetTemp = 115.0 },
    new { Name = "Т15-Т16 (Вихід на пряму)", Ticks = 45, TargetSpeed = 220.0, TargetTemp = 98.0 }
};

double currentSpeed = 0;
double currentTireTemp = 80;
var random = new Random();

while (!Console.KeyAvailable)
{
    foreach (var segment in shanghaiProfile)
    {
        Console.WriteLine($"\n🏎️ Сектор: {segment.Name}");

        for (int i = 0; i < segment.Ticks; i++)
        {
            if (Console.KeyAvailable) break;

            // Плавно наближаємо поточні значення до цільових (імітація фізики авто)
            currentSpeed += (segment.TargetSpeed - currentSpeed) * 0.08;
            currentTireTemp += (segment.TargetTemp - currentTireTemp) * 0.05;

            // Додаємо трохи "шуму" (реалізм роботи датчиків)
            var noisySpeed = currentSpeed + (random.NextDouble() * 2 - 1);
            var noisyTemp = currentTireTemp + (random.NextDouble() * 1.5 - 0.75);

            var data = new TelemetryData(
                CarId: "Mercedes AMG Petronas F1 Team",
                Speed: Math.Round(Math.Max(0, noisySpeed), 1),
                EngineTemp: random.Next(100, 120),
                TireTemp: Math.Round(noisyTemp, 1),
                BatteryCharge: Math.Round(random.NextDouble() * 100, 2),
                Timestamp: DateTimeOffset.UtcNow.ToUnixTimeMilliseconds()
            );

            var message = JsonSerializer.Serialize(data);
            var body = Encoding.UTF8.GetBytes(message);

            await channel.BasicPublishAsync(exchange: string.Empty, routingKey: "telemetry_queue", body: body);

            Console.WriteLine($"Швидкість: {data.Speed,5:F1} км/год | Гума: {data.TireTemp,5:F1}°C");

            await Task.Delay(100);
        }
    }
}

