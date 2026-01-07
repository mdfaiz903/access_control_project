from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import AccessLog
import subprocess
from datetime import datetime
import os

LOG_FILE = 'system_events.log'

def write_to_log(message):
    """Write message to log file using subprocess"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = f"[{timestamp}] - {message}\n"
    
    # Use subprocess to write to file
    try:
        if os.name == 'nt':  # Windows
            subprocess.run(
                ['cmd', '/c', f'echo {log_entry} >> {LOG_FILE}'],
                check=True,
                shell=True
            )
        else:  # Unix/Linux/Mac
            subprocess.run(
                ['sh', '-c', f'echo "{log_entry}" >> {LOG_FILE}'],
                check=True
            )
    except subprocess.CalledProcessError as e:
        print(f"Error writing to log: {e}")

@receiver(post_save, sender=AccessLog)
def log_access_creation(sender, instance, created, **kwargs):
    """Log when a new AccessLog is created"""
    if created:
        status = "GRANTED" if instance.access_granted else "DENIED"
        message = f"CREATE: Access log created for card {instance.card_id}. Status: {status}."
        write_to_log(message)

@receiver(post_delete, sender=AccessLog)
def log_access_deletion(sender, instance, **kwargs):
    """Log when an AccessLog is deleted"""
    message = f"DELETE: Access log (ID: {instance.id}) for card {instance.card_id} was deleted."
    write_to_log(message)