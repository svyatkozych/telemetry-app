public record TelemetryData(
    string CarId,
    double Speed,
    double EngineTemp,
    double TireTemp,
    double BatteryCharge,
    long Timestamp
);