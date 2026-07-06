from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Bike',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('bike_type', models.CharField(choices=[('road', 'Road'), ('mountain', 'Mountain'), ('city', 'City'), ('hybrid', 'Hybrid'), ('kids', 'Kids')], default='city', max_length=20)),
                ('description', models.TextField(blank=True)),
                ('price_per_hour', models.DecimalField(decimal_places=2, max_digits=8)),
                ('frame', models.CharField(blank=True, max_length=100)),
                ('gears', models.CharField(blank=True, max_length=100)),
                ('brakes', models.CharField(blank=True, max_length=100)),
                ('wheel_size', models.CharField(blank=True, max_length=50)),
                ('weight', models.CharField(blank=True, max_length=50)),
                ('max_load', models.CharField(blank=True, max_length=50)),
                ('rating', models.DecimalField(decimal_places=1, default=4.5, max_digits=2)),
                ('image', models.ImageField(blank=True, null=True, upload_to='bikes/')),
                ('is_available', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='BikeFeature',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('label', models.CharField(max_length=60)),
                ('bike', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='features', to='bikes.bike')),
            ],
        ),
    ]
