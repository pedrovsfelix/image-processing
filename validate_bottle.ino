const int led = 13;

void setup() {
  Serial.begin(9600);
  pinMode(led, OUTPUT);
}

void loop() {

  if (Serial.available()) {

    char comando = Serial.read();

    if (comando == 'H') {
      digitalWrite(led, HIGH);
    }

    if (comando == 'L') {
      digitalWrite(led, LOW);
    }

  }

}