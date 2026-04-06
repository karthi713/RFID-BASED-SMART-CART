#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN 10
#define RST_PIN 9

MFRC522 mfrc522(SS_PIN, RST_PIN);

void setup() {
  Serial.begin(9600); 
  SPI.begin();
  mfrc522.PCD_Init();
  Serial.println("--- System Ready ---");
}

void loop() {
  if (!mfrc522.PICC_IsNewCardPresent() || !mfrc522.PICC_ReadCardSerial()) {
    return;
  }

  String tagID = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    tagID += String(mfrc522.uid.uidByte[i] < 0x10 ? "0" : "");
    tagID += String(mfrc522.uid.uidByte[i], HEX);
  }
  tagID.toUpperCase();

  // --- Logic to Name items and send specific numbers to NodeMCU ---
  if (tagID == "215DB526") {
    Serial.println("1");             // Send '1' to NodeMCU
    // Serial.println("CHOCOLATE");  // Uncomment this if you only want to see text
  } 
  else if (tagID == "90201321") {
    Serial.println("2");             // Send '2' to NodeMCU
  } 
  else if (tagID == "C1602419") {
    Serial.println("3");             // Send '3' to NodeMCU
  } 
  else if (tagID == "F3112C1E") {
    Serial.println("4");             // Send '4' to NodeMCU
  }
  
  delay(6000); // Wait 16s to match ThingSpeak's upload limit
}