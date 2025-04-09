from datetime import timedelta
from django.utils.timezone import now
from .models import Assignment, AssessmentMark
print("hey")
def notification_context(request):
    if request.user.is_authenticated:
        today = now()
        soon = today + timedelta(days=2)

        assignments = Assignment.objects.filter(
            student=request.user,
            is_completed=False,
            due_date__range=(today, soon)
        )

        assessments = AssessmentMark.objects.filter(
            student=request.user,
            date__range=(today, soon)
        )

        notifications = list(assignments) + list(assessments)
        print(notifications)
        return {
            'notifications': notifications,
            'notification_count': len(notifications)
        }

    return {}
