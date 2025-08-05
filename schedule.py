from datetime import datetime, timedelta
from models.task import Task, PriorityEnum

def schedule_tasks(tasks, start_hour=9, end_hour=17):
    # Sort by priority (high > medium > low), then by duration (shortest first)
    priority_order = {'high': 0, 'medium': 1, 'low': 2}
    tasks_sorted = sorted(tasks, key=lambda t: (priority_order[t['priority']], t['duration_minutes']))
    schedule = []
    current_time = datetime.combine(datetime.today(), datetime.min.time()).replace(hour=start_hour, minute=0)
    end_time = current_time.replace(hour=end_hour, minute=0)
    for task in tasks_sorted:
        task_duration = timedelta(minutes=task['duration_minutes'])
        if current_time + task_duration > end_time:
            break
        schedule.append({
            'start_time': current_time.strftime('%H:%M'),
            'end_time': (current_time + task_duration).strftime('%H:%M'),
            'title': task['title']
        })
        current_time += task_duration
    return schedule
