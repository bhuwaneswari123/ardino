#include <DHT.h>

#define DHT_PIN  2
#define DHT_TYPE DHT22
#define FAN_PIN  9

// Setpoints
const float TEMP_FAN_ON = 20.0;  // Temperature in °C
const float HUM_FAN_ON  = 70.0;  // Humidity in %RH

DHT dht(DHT_PIN, DHT_TYPE);

void setup() {
  Serial.begin(9600);
  pinMode(FAN_PIN, OUTPUT);
  digitalWrite(FAN_PIN, LOW);
  dht.begin();
}

void loop() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();

  if (isnan(h) || isnan(t)) {
    Serial.println("DHT22 read failed - check wiring");
    digitalWrite(FAN_PIN, LOW);
    delay(2000);
    return;
  }

  // Turn ON fan if temperature reaches 20°C
  // OR humidity reaches 70%
  if (t >= TEMP_FAN_ON || h >= HUM_FAN_ON) {
    digitalWrite(FAN_PIN, HIGH);
    Serial.println("Fan ON");
  }
  else {
    digitalWrite(FAN_PIN, LOW);
    Serial.println("Fan OFF");
  }

  Serial.print("Temperature: ");
  Serial.print(t);
  Serial.print(" °C | Humidity: ");
  Serial.print(h);
  Serial.println(" %");

  delay(2000);
}
