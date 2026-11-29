---
name: hardware-bringup
description: >-
  Write or update WeedSpray wiring and first-flight cards from the BOM
  (hardware/wiring.md, hardware/first-flight.md). Maiden keeps the pump
  disconnected. Never tell the operator to arm without RC-in-hand language.
---

# Hardware bring-up card

## When to use

Operator has a BOM, received parts, or asks how to wire lidar/pump/companion. Prefer the `hardware` agent for the full bring-up.

## Steps

1. Map each `bom/current.csv` line to a connector (power, UART, PWM, USB, WiFi).
2. Update `hardware/wiring.md`. Pump path must allow leaving it disconnected.
3. Update `hardware/first-flight.md` in three phases: bench no-props, maiden no-spray, spray over a tray at 6–12 in AGL.
4. Call out prop-in-grass and wet electronics risks; pump current vs battery/ESC.

## Validate

No “now arm it” without RC-in-hand language. Voltages consistent with the BOM. Maiden pump open/fused off.
