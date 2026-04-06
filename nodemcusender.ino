#include <ESP8266WiFi.h>
#include <ThingSpeak.h>

const char* ssid = "Poco c61";      
const char* password = "12346778"; 

unsigned long myChannelNumber = 3312720; 
const char* myWriteAPIKey = "ILXKQKODOBFZSSUF"; 

WiFiClient client;

void setup() {
  Serial.begin(9600); 
  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);
  
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
  ThingSpeak.begin(client);
}

void loop() {
  if (Serial.available() > 0) {
    // Read the number sent by Arduino (1, 2, 3, or 4)
    String incomingData = Serial.readStringUntil('\n');
    incomingData.trim();

    if (incomingData.length() > 0) {
      int itemID = incomingData.toInt(); // Convert string to integer

      // Upload the item number to ThingSpeak Field 1
      ThingSpeak.writeField(myChannelNumber, 1, itemID, myWriteAPIKey);
    }
  }
}