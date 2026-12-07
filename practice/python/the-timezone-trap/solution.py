from datetime import datetime, timedelta

def sf_trip_months(trips: list[dict]) -> dict[str, str]:
  completed_trips = {}
  for trip in trips:
    if trip["status"] == "completed" and trip["city"] == "San Francisco":
      dt_obj = datetime.strptime(trip["completed_utc"], "%Y-%m-%dT%H:%M:%SZ")
      converted_dt = dt_obj - timedelta(hours=8)
      final_dt = converted_dt.strftime("%Y-%m")
      completed_trips[trip["trip_id"]] = final_dt
  
  return completed_trips
