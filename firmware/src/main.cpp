#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include "MAX30100_PulseOximeter.h"
#include <OneWire.h>
#include <DallasTemperature.h>
#include <FS.h>
#include <SD.h>
#include <SPI.h>

// --- Configuration ---
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* mqtt_server = "YOUR_MQTT_BROKER_IP";
const int mqtt_port = 1883;
const char* mqtt_topic = "mediedge/vitals";

// --- Hardware Pins ---
#define BUZZER_PIN 18
#define ONE_WIRE_BUS 4 // DS18B20 Data pin
#define SD_CS_PIN 5

// --- Objects ---
WiFiClient espClient;
PubSubClient client(espClient);
PulseOximeter pox;
OneWire oneWire(ONE_WIRE_BUS);
DallasTemperature sensors(&oneWire);
LiquidCrystal_I2C lcd(0x27, 16, 2); // Adjust address if needed

// --- Variables ---
uint32_t tsLastReport = 0;
#define REPORTING_PERIOD_MS 30000

float currentHeartRate = 0;
int currentSpO2 = 0;
float currentTemp = 0;

void onBeatDetected() {
    Serial.println("Beat!");
}

void setupWifi() {
    delay(10);
    Serial.println();
    Serial.print("Connecting to ");
    Serial.println(ssid);
    WiFi.begin(ssid, password);
    while (WiFi.status() != WL_CONNECTED) {
        delay(500);
        Serial.print(".");
    }
    Serial.println("\nWiFi connected");
}

void reconnect() {
    while (!client.connected()) {
        Serial.print("Attempting MQTT connection...");
        if (client.connect("ESP32Client_MediEdge")) {
            Serial.println("connected");
        } else {
            Serial.print("failed, rc=");
            Serial.print(client.state());
            Serial.println(" try again in 5 seconds");
            delay(5000);
        }
    }
}

void alertLocally(const char* msg) {
    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("! WARNING !");
    lcd.setCursor(0, 1);
    lcd.print(msg);
    digitalWrite(BUZZER_PIN, HIGH);
    delay(2000);
    digitalWrite(BUZZER_PIN, LOW);
}

void setup() {
    Serial.begin(115200);
    pinMode(BUZZER_PIN, OUTPUT);
    digitalWrite(BUZZER_PIN, LOW);

    // Initialize LCD
    lcd.init();
    lcd.backlight();
    lcd.setCursor(0, 0);
    lcd.print("MediEdge Init...");

    setupWifi();
    client.setServer(mqtt_server, mqtt_port);

    // Initialize DS18B20
    sensors.begin();

    // Initialize MAX30100
    Serial.print("Initializing MAX30100..");
    if (!pox.begin()) {
        Serial.println("FAILED");
        lcd.clear();
        lcd.print("MAX30100 FAIL");
        for(;;);
    } else {
        Serial.println("SUCCESS");
    }
    pox.setOnBeatDetectedCallback(onBeatDetected);

    // Initialize SD Card
    if (!SD.begin(SD_CS_PIN)) {
        Serial.println("Card Mount Failed");
    } else {
        Serial.println("SD Card initialized.");
    }
    
    lcd.clear();
}

void saveDataOffline(String jsonString) {
    File file = SD.open("/offline_data.txt", FILE_APPEND);
    if (!file) {
        Serial.println("Failed to open file for appending");
        return;
    }
    if (file.println(jsonString)) {
        Serial.println("Data saved to SD");
    } else {
        Serial.println("Append failed");
    }
    file.close();
}

void loop() {
    if (!client.connected() && WiFi.status() == WL_CONNECTED) {
        reconnect();
    }
    if (client.connected()) {
        client.loop();
    }

    // Update MAX30100
    pox.update();

    if (millis() - tsLastReport > REPORTING_PERIOD_MS) {
        currentHeartRate = pox.getHeartRate();
        currentSpO2 = pox.getSpO2();
        
        sensors.requestTemperatures(); 
        currentTemp = sensors.getTempCByIndex(0);

        Serial.print("HR: ");
        Serial.print(currentHeartRate);
        Serial.print(" bpm / SpO2: ");
        Serial.print(currentSpO2);
        Serial.print("% / Temp: ");
        Serial.print(currentTemp);
        Serial.println("C");

        // Display on LCD
        lcd.clear();
        lcd.setCursor(0, 0);
        lcd.print("HR:"); lcd.print((int)currentHeartRate); lcd.print(" O2:"); lcd.print(currentSpO2);
        lcd.setCursor(0, 1);
        lcd.print("T:"); lcd.print(currentTemp); lcd.print("C");

        // Simple local threshold check
        if (currentSpO2 > 0 && currentSpO2 < 90) {
            alertLocally("Low SpO2!");
        } else if (currentHeartRate > 120 || (currentHeartRate > 0 && currentHeartRate < 40)) {
            alertLocally("Abnormal HR!");
        } else if (currentTemp > 38.0) {
            alertLocally("High Temp!");
        }

        // Build JSON payload
        StaticJsonDocument<200> doc;
        doc["device_id"] = "ESP32_001";
        doc["heart_rate"] = currentHeartRate;
        doc["spo2"] = currentSpO2;
        doc["temperature"] = currentTemp;

        char jsonBuffer[256];
        serializeJson(doc, jsonBuffer);

        // Publish to MQTT or save offline
        if (client.connected()) {
            client.publish(mqtt_topic, jsonBuffer);
        } else {
            saveDataOffline(String(jsonBuffer));
        }

        tsLastReport = millis();
    }
}
