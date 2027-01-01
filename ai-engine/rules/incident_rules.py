import time


class IncidentManager:

    def __init__(self, violation_duration=5):

        self.violation_duration = violation_duration
        self.states = {}

    def update(self, worker_statuses):

        now = time.monotonic()
        incidents = []
        observed_keys = set()

        for worker_id, statuses in worker_statuses.items():

            for violation_type, status in statuses.items():

                key = (worker_id, violation_type)

                observed_keys.add(key)

                state = self.states.setdefault(
                    key,
                    {
                        "started": None,
                        "reported": False,
                        "clear_started": None,
                        "last_seen": now
                    }
                )

                # Reset timers after a long observation gap
                if now - state["last_seen"] > 2:

                    state["started"] = None
                    state["clear_started"] = None

                state["last_seen"] = now

                if status == "MISSING":

                    state["clear_started"] = None

                    if state["reported"]:
                        continue

                    if state["started"] is None:
                        state["started"] = now

                    duration = now - state["started"]

                    if duration >= self.violation_duration:

                        incidents.append({
                            "worker_track_id": worker_id,
                            "violation": violation_type,
                            "duration_seconds": round(duration, 2),
                            "status": "PENDING_REVIEW"
                        })

                        state["reported"] = True

                elif status == "DETECTED":

                    state["started"] = None

                    if state["clear_started"] is None:
                        state["clear_started"] = now

                    # Require two seconds of positive PPE
                    # detections before allowing another incident
                    if now - state["clear_started"] >= 2:
                        state["reported"] = False

                else:

                    # Unknown observations stop the timer
                    state["started"] = None
                    state["clear_started"] = None

        # Handle workers who are no longer visible
        for key in list(self.states):

            if key not in observed_keys:

                state = self.states[key]

                state["started"] = None
                state["clear_started"] = None

                if now - state["last_seen"] > 30:
                    del self.states[key]

        return incidents