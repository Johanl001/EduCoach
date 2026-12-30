from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta, timezone


def _ensure_aware(dt: datetime) -> datetime:
    """Ensure a datetime is timezone-aware; assume UTC if naive."""
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt


class CalendarAPI:
    def __init__(self):
        self.events = []

    def schedule_study_session(self, student_id: str, subject: str, topic: str,
                              start_time: datetime, duration_minutes: int) -> Dict[str, Any]:
        """
        Schedule a study session for a student.

        Args:
            student_id (str): Unique identifier for the student
            subject (str): Subject of the study session
            topic (str): Topic to study
            start_time (datetime): Start time of the session (must be future, timezone-aware)
            duration_minutes (int): Duration of the session in minutes (must be positive)

        Returns:
            Dict[str, Any]: Scheduled event details

        Raises:
            ValueError: If duration is not positive or start_time is in the past
        """
        if duration_minutes <= 0:
            raise ValueError("duration_minutes must be positive")

        start_time = _ensure_aware(start_time)
        now = datetime.now(timezone.utc)
        if start_time <= now:
            raise ValueError("start_time must be in the future")

        end_time = start_time + timedelta(minutes=duration_minutes)

        event = {
            "id": len(self.events) + 1,
            "student_id": student_id,
            "subject": subject,
            "topic": topic,
            "start_time": start_time.isoformat(),
            "end_time": end_time.isoformat(),
            "duration_minutes": duration_minutes,
            "status": "scheduled"
        }

        self.events.append(event)
        return event

    def get_student_schedule(self, student_id: str, start_date: Optional[datetime] = None,
                           end_date: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """
        Get a student's scheduled study sessions.

        Args:
            student_id (str): Unique identifier for the student
            start_date (datetime): Start date for filtering (optional, timezone-aware)
            end_date (datetime): End date for filtering (optional, timezone-aware)

        Returns:
            List[Dict[str, Any]]: List of scheduled events
        """
        student_events = [event for event in self.events if event["student_id"] == student_id]

        if start_date:
            start_date = _ensure_aware(start_date)
            student_events = [event for event in student_events
                            if _ensure_aware(datetime.fromisoformat(event["start_time"])) >= start_date]

        if end_date:
            end_date = _ensure_aware(end_date)
            student_events = [event for event in student_events
                            if _ensure_aware(datetime.fromisoformat(event["start_time"])) <= end_date]

        return student_events

    def cancel_event(self, event_id: int, student_id: Optional[str] = None) -> bool:
        """
        Cancel a scheduled event.

        Args:
            event_id (int): ID of the event to cancel
            student_id (str): Optional student ID to verify ownership

        Returns:
            bool: True if event was canceled, False if not found
        """
        for i, event in enumerate(self.events):
            if event["id"] == event_id:
                if student_id is not None and event["student_id"] != student_id:
                    return False
                event["status"] = "cancelled"
                return True
        return False


def get_upcoming_events(days_ahead: int = 7) -> List[Dict[str, Any]]:
    """
    Retrieve upcoming academic events within a specified number of days.

    Returns actual scheduled events from the calendar, not sample data.

    Args:
        days_ahead (int): Number of days to look ahead for events (default: 7)

    Returns:
        List[Dict]: List of upcoming events
    """
    now = datetime.now(timezone.utc)
    cutoff = now + timedelta(days=days_ahead)

    upcoming = []
    for event in calendar.events:
        if event["status"] != "scheduled":
            continue
        start_time = _ensure_aware(datetime.fromisoformat(event["start_time"]))
        if now <= start_time <= cutoff:
            upcoming.append(event)

    return upcoming

# Global calendar instance for the application
calendar = CalendarAPI()

def schedule_study_session(student_id: str, subject: str, topic: str, 
                          start_time_str: str, duration_minutes: int) -> Dict[str, Any]:
    """
    Schedule a study session (wrapper function for MCP tool).
    
    Args:
        student_id (str): Unique identifier for the student
        subject (str): Subject of the study session
        topic (str): Topic to study
        start_time_str (str): Start time in ISO format
        duration_minutes (int): Duration of the session in minutes
        
    Returns:
        Dict[str, Any]: Scheduled event details
    """
    start_time = datetime.fromisoformat(start_time_str)
    return calendar.schedule_study_session(student_id, subject, topic, start_time, duration_minutes)

def get_student_schedule(student_id: str, start_date_str: Optional[str] = None, 
                        end_date_str: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Get a student's schedule (wrapper function for MCP tool).
    
    Args:
        student_id (str): Unique identifier for the student
        start_date_str (str): Start date in ISO format (optional)
        end_date_str (str): End date in ISO format (optional)
        
    Returns:
        List[Dict[str, Any]]: List of scheduled events
    """
    start_date = datetime.fromisoformat(start_date_str) if start_date_str else None
    end_date = datetime.fromisoformat(end_date_str) if end_date_str else None
    
    return calendar.get_student_schedule(student_id, start_date, end_date)

if __name__ == "__main__":
    # Test the functions
    from datetime import datetime
    
    # Schedule a study session
    start_time = datetime.now() + timedelta(days=1)
    event = schedule_study_session(
        student_id="student_01",
        subject="Math",
        topic="Algebra",
        start_time_str=start_time.isoformat(),
        duration_minutes=60
    )
    print("Scheduled Event:", event)
    
    # Get student schedule
    schedule = get_student_schedule("student_01")
    print("Student Schedule:", schedule)