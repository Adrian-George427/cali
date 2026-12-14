def on_forever():
    # Abstand in cm messen
    abstand = calliBot2.entfernung(C2Einheit.CM)

    if abstand < 15:
        # Hindernis erkannt: Stoppen & rote LEDs an
        calliBot2.motor_stop(C2Motor.BEIDE, C2Stop.BREMSEN)
        calliBot2.set_rgb_led(C2RgbLed.ALL, 255, 0, 0)
        calliBot2.set_led(C2Sensor.LINKS, C2Dir.VORWAERTS)
        calliBot2.set_led(C2Sensor.RECHTS, C2Dir.VORWAERTS)
        basic.pause(300)

        # Kurz zurücksetzen und auf der Stelle drehen
        calliBot2.motor(C2Motor.BEIDE, C2Dir.RUECKWAERTS, 40)
        basic.pause(400)
        calliBot2.motor(C2Motor.LINKS, C2Dir.VORWAERTS, 50)
        calliBot2.motor(C2Motor.RECHTS, C2Dir.RUECKWAERTS, 50)
        basic.pause(450)
    else:
        # Freie Fahrt: Grüne LEDs & vorwärts fahren
        calliBot2.set_rgb_led(C2RgbLed.ALL, 0, 255, 0)
        calliBot2.set_led(C2Sensor.LINKS, C2Dir.RUECKWAERTS)
        calliBot2.set_led(C2Sensor.RECHTS, C2Dir.RUECKWAERTS)
        calliBot2.motor(C2Motor.BEIDE, C2Dir.VORWAERTS, 60)

    basic.pause(50)

basic.forever(on_forever)
