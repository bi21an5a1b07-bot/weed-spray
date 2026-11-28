---- MODULE Mission ----
\* WeedSpray mission FSM scaffolding (TLA+).
\* Not executable product code. Normative behavior: GROK.md + bot_files/.
\*
\* Invariants to check with TLC once the model is filled in:
\*   InvNoUnconfirmedSpray == \A id \in Detections: pump_pulse[id] => confirmed[id]
\*   InvInjectNotConfirm  == \A id \in Detections: ~injected_implies_confirmed[id]
\*   InvFailsafePumpOff   == failsafe => pump = "off"
\*   InvVisitRequiresConfirm == visiting[id] => confirmed[id]
\*
\* Do not weaken human confirm. Do not invent PX4 parameters in this model.

EXTENDS Integers, Sequences, TLC

CONSTANTS DetectionIds

VARIABLES
  phase,       \* "idle" | "scanning" | "awaiting_confirm" | "visiting" | "rtl" | "failsafe"
  confirmed,   \* [id -> BOOLEAN]
  pump,        \* "off" | "on"
  visiting     \* SUBSET DetectionIds

TypeOK ==
  /\ phase \in {"idle", "scanning", "awaiting_confirm", "visiting", "rtl", "failsafe"}
  /\ pump \in {"off", "on"}
  /\ confirmed \in [DetectionIds -> BOOLEAN]
  /\ visiting \subseteq DetectionIds

InvNoUnconfirmedSpray ==
  pump = "on" => \E id \in visiting: confirmed[id]

InvFailsafePumpOff ==
  phase = "failsafe" => pump = "off"

\* Init / Next left as stubs — expand when running TLC.
Init ==
  /\ phase = "idle"
  /\ pump = "off"
  /\ confirmed = [id \in DetectionIds |-> FALSE]
  /\ visiting = {}

Next == UNCHANGED <<phase, confirmed, pump, visiting>>

Spec == Init /\ [][Next]_<<phase, confirmed, pump, visiting>>

THEOREM Spec => [](TypeOK /\ InvNoUnconfirmedSpray /\ InvFailsafePumpOff)
====
