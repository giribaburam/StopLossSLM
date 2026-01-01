# This file makes the 'modules' directory a Python package
# It exposes the 'run' function from each file for the Master Controller

from . import (
    intake, gap_finder, spd_audit, adjudication, nurse_summary,
    laser_id, pbm_crosswalk, trigger_monitor, fwa_detector,
    leakage_analysis, renewal_narrative, competitor_scan,
    plan_optimization, endorsement_gen, bordereau_gen
)

all_modules = [
    intake, gap_finder, spd_audit, adjudication, nurse_summary,
    laser_id, pbm_crosswalk, trigger_monitor, fwa_detector,
    leakage_analysis, renewal_narrative, competitor_scan,
    plan_optimization, endorsement_gen, bordereau_gen
]

