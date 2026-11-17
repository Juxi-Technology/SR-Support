// ======================================================== servo profile ====
// ALL servo-model-specific parameters live in this file. When the servo is
// changed, edit ONLY this file (pulse range, centers, direction, joint
// limits); the rest of this firmware -- and the old sr_support_b_ptk build --
// stay untouched.
//
// Current profile: PTK7452MG, 180 deg PWM, metal gear, 23.6 x 26.9 x 11.7 mm,
// ~12.2 g, 25T, 4.8-7.4 V. Official torque 2.8/3.4/4.5 kg*cm at 4.8/6/7.4 V.
// Center is 1520 us on many PTK batches; 500-2500 us spans about 180 deg.

#pragma once

#define SERVO_FREQ_HZ 50
// ESP32-S3 LEDC max resolution is 14 bits (CONFIG_SOC_LEDC_TIMER_BIT_WIDTH=14).
// 14 bits at 50 Hz gives ~1.22 us per count; 16-bit makes ledcAttach() fail.
#define SERVO_RES_BITS 14

#define SERVO_US_PER_RAD 636.62f  // 2000 us / pi
#define SERVO_MIN_US 500
#define SERVO_MAX_US 2500

// Direction confirmed on hardware 2026-10-22: shoulder +q moves the big arm
// toward -Y, elbow +q moves the forearm toward +X (same as the sim joints).
#define SERVO_SHOULDER_SIGN -1.0f
#define SERVO_ELBOW_SIGN -1.0f

// Visual-center zero (operator zero 2026-11-03). Shoulder zero after the horn
// re-index (2 teeth, ~29 deg): the vertical arm sits 320 us above the servo's
// electrical centre, leaving ~119 deg of travel toward the get-up side (us
// down to 500) and ~60 deg the other way.
#define SERVO_CENTER_US 1456.0f
#define SERVO_SHOULDER_CENTER_US 1681.0f

// Joint command limits used by the policy and the scripted routine (mirrors
// the b39h26ri_sr5 sim spec). Mechanical travel is slightly wider on the
// short side. The shoulder horn is re-indexed ~29 deg (2 teeth on the 25T
// spline), so the usable window is asymmetric.
#define Q_HALF_RANGE 1.55f
#define Q_SHOULDER_MIN (-1.85f)  // -1.07 was a config choice, not a measured
                                 // stop (roll_neg presses to -1.45)
#define Q_SHOULDER_MAX (1.82f)
#define Q_ELBOW_MIN (-0.90f)
#define Q_ELBOW_MAX (0.70f)
