import json
from channels.generic.websocket import AsyncWebsocketConsumer

class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # We will add all connecting clients to a single group 'global_notifications'
        self.group_name = 'global_notifications'

        # Join the global notifications group
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # Leave the group
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    # Receive message from room group
    async def notification_message(self, event):
        message = event['message']
        is_admin_only = event.get('is_admin_only', False)
        status = event.get('status', '')

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'message': message,
            'is_admin_only': is_admin_only,
            'status': status
        }))
