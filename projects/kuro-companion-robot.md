# Kuro companion robot

Kunaforgj · Founder & Robotics Developer · Jetson Orin Nano · Python · OpenCV · ESP32

**Working prototype**

## How can a small robot communicate attention through movement?

I combined a screen-based face, local control and servo motion to coordinate greetings and gestures. I demonstrated a greeting and wave offline at WPI.

## Result

The WPI demo showed Kuro greeting a visitor and waving offline. Local controls let me coordinate the gesture and expression without a network connection.

## Coordinating expression and motion

Kuro stands for Kinetic Utility Robot. The physical prototype brings together a Jetson Orin Nano, a camera, microphone array, screen and ESP32 controllers. Python coordinates the interaction while the motion controller handles servo commands. A greeting combines a face cue with a physical gesture.

## Demonstrating the interaction

The WPI demonstration used a local greeting and wave sequence. Running those actions offline made it possible to present the interaction without relying on connectivity. I separate the working gestures from research into longer conversations, memory and mobility. Nox is the digital guide for this portfolio.

## Inside the offline greeting

The WPI demonstration focused on a short interaction. A visitor sees the robot acknowledge them through its face and a physical wave. Select a subsystem to follow the sequence.

### Input

**Local greeting cue**

A local control can start the greeting without a cloud service. The prototype also includes a camera, microphone array and motion sensors. A manually triggered wave makes the movement repeatable during a demonstration.

> Demo controls · greeting and wave can be triggered separately

### Coordination

**Jetson Orin Nano**

Python coordinates the interaction on the onboard computer. The screen displays the face while the movement controller receives commands. Keeping the greeting sequence local removes a network dependency from this specific interaction.

> Local cue → expression and gesture commands

### Motion

**ESP32 and servo control**

Arm movement depends on the shoulder and elbow working together. The prototype also has wrist and finger servos. A visitor experiences the gesture as a single wave even though several actuators contribute.

> Controller → servo driver → physical movement

### Demonstration

**Greeting and wave**

The offline test demonstrated a short, coordinated response. Longer conversations, persistent memory and mobile navigation remain separate development goals. Nox is the website guide, distinct from the physical Kuro build.

> Observed at WPI · local greeting and physical wave

## Next check

The next useful measurement would be the delay from the greeting cue to the first visible motion across repeated trials. Recording missed cues and incomplete waves separately would help isolate software timing from mechanical issues.

## Evidence and scope

Kuro prototype build and WPI demonstration. The walkthrough describes the physical system. This page does not send hardware commands.

[All projects](../README.md)
