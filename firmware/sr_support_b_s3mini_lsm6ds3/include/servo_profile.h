// ======================================================== servo profile ====
// ALL servo-model-specific parameters live in this file. When the servo is
// changed, edit ONLY this file (pulse range, centers, direction, joint
// limits); the rest of this firmware -- and the old sr_support_b_ptk build --
// stay untouched.
//
// Current profile: SG90 (9 g analog micro servo), 3-wire PWM, PHYSICAL stops
// at about 180 deg of travel. Verified 2026-11-27 on the SuperMini hardware:
// +-0.8 rad commanded gives ~46 deg of horn travel (standard ~10.5 us/deg),
// and the full +-1.4 rad range stays clear of the mechanical stops.
// SG90: 4.8-6 V, ~1.8 kg*cm at 4.8 V, plastic gears -- never park against a
// mechanical stop, and make sure the frame does not squeeze the servo (a
// tight mount binds the gear train and the horn stops returning to center).

#pragma once

#define SERVO_FREQ_HZ 50
// ESP32-S3 LEDC max resolution is 14 bits (CONFIG_SOC_LEDC_TIMER_BIT_WIDTH=14).
// 14 bits at 50 Hz gives ~1.22 us per count; 16-bit makes ledcAttach() fail.
#define SERVO_RES_BITS 14

#define SERVO_US_PER_RAD 572.96f  // (MAX-MIN) = 180 deg; refine after sweep
#define SERVO_MIN_US 600
#define SERVO_MAX_US 2400

// Direction confirmed on hardware 2026-10-22: shoulder +q moves the big arm
// toward -Y, elbow +q moves the forearm toward +X (same as the sim joints).
#define SERVO_SHOULDER_SIGN -1.0f
#define SERVO_ELBOW_SIGN -1.0f

// Visual-center zero (operator zero 2026-11-03). Shoulder zero after the horn
// re-index (2 teeth, ~29 deg): the vertical arm sits 320 us above the servo's
// electrical centre, leaving ~119 deg of travel toward the get-up side (us
// down to 500) and ~60 deg the other way.
#define SERVO_CENTER_US 1500.0f
#define SERVO_SHOULDER_CENTER_US 1500.0f

// Joint command limits used by the policy and the scripted routine (mirrors
// the b39h26ri_sr5 sim spec). Mechanical travel is slightly wider on the
// short side. The shoulder horn is re-indexed ~29 deg (2 teeth on the 25T
// spline), so the usable window is asymmetric.
#define Q_HALF_RANGE 1.45f
#define Q_SHOULDER_MIN (-1.45f)  // SG90 physical 180 deg: stay inside +-83 deg
#define Q_SHOULDER_MAX (1.45f)
#define Q_ELBOW_MIN (-1.45f)
#define Q_ELBOW_MAX (1.45f)
