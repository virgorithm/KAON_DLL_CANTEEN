from django.db import migrations


def confirm_existing_orders(apps, schema_editor):
    Order = apps.get_model('orders', 'Order')
    Order.objects.all().update(payment_status='confirmed')


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0011_order_payment_status'),
    ]

    operations = [
        migrations.RunPython(confirm_existing_orders, migrations.RunPython.noop),
    ]
