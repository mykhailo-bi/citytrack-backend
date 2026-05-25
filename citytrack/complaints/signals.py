from django.db.models.signals import post_save
from django.dispatch import receiver
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import Complaint

@receiver(post_save, sender=Complaint)
def announce_new_complaint(sender, instance, created, **kwargs):
    channel_layer = get_channel_layer()
    
    is_admin_only = False
    
    if created:
        message = f"Нова скарга: {instance.title}"
        if instance.status != 'published':
            is_admin_only = True
    else:
        message = f"Оновлено скаргу: {instance.title} (Статус: {instance.get_status_display()})"
        if instance.status != 'published' and instance.status != 'resolved' and instance.status != 'denied':
            is_admin_only = True
        
    async_to_sync(channel_layer.group_send)(
        'global_notifications',
        {
            'type': 'notification_message',
            'message': message,
            'is_admin_only': is_admin_only,
            'status': instance.status
        }
    )
