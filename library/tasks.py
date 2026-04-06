from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings

from collections import defaultdict
from .models import Loan

@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by {loan.due_date}.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass

@shared_task
def check_overdue_loans():
    overdue_loans = (
        Loan.objects.filter(is_required=False, due_date__lt=timezone.localdate())
        .select_related('book', 'member__user')
        .order_by('member_id', 'due_date', 'id')
    )
    
    overdue_loans_by_member = defaultdict(list)
    for loan in overdue_loans:
        if loan.member.user.email:
            overdue_loans_by_member[loan.member_id].append(loan)
    
    notified_members = 0
    for member_loans in overdue_loans_by_member.values():
        member = member_loans[0].member.user
        overdue_books = "\n".join(
            f'- "{loan.book.title}" due {loan.due_date}'
            for loan in member_loans
        )
        send_mail(
            subject='Overdue library loans',
            message=f'Hello {member.username},\n\nThe following loans are overdue"{overdue_books}".\nPlease return it as soon as possible.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member.email],
            fail_silently=False,
        )
        notified_members += 1
    
    return notified_members