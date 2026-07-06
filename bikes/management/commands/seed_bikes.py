from django.core.management.base import BaseCommand
from bikes.models import Bike, BikeFeature
from bookings.models import PickupLocation


class Command(BaseCommand):
    help = 'Seeds the database with sample Tazanco Cycles bikes and pickup locations.'

    def handle(self, *args, **options):
        if Bike.objects.exists():
            self.stdout.write(self.style.WARNING('Bikes already exist — skipping seed.'))
            return

        bikes_data = [
            {
                'name': 'Road Racer X1', 'bike_type': 'road', 'price_per_hour': 2500, 'rating': 4.9,
                'frame': 'Carbon Fiber', 'gears': '21-Speed Shimano', 'brakes': 'Dual-Pivot Caliper',
                'wheel_size': '700c', 'weight': '8.2 kg', 'max_load': '110 kg',
                'description': 'The Road Racer X1 is built for riders who crave speed without compromise. Its lightweight carbon frame paired with a precision 21-speed drivetrain makes it equally suited to long-distance touring and competitive sprints.',
                'features': ['Lightweight build', 'Puncture-resistant tires', 'Quick-release wheels', 'Aero handlebar'],
            },
            {
                'name': 'Trail Blazer MTB', 'bike_type': 'mountain', 'price_per_hour': 3000, 'rating': 4.8,
                'frame': 'Aluminum Alloy', 'gears': '27-Speed Shimano', 'brakes': 'Hydraulic Disc',
                'wheel_size': '29"', 'weight': '13.5 kg', 'max_load': '120 kg',
                'description': 'Tackle rocky trails, steep climbs, and muddy descents with total confidence. Full suspension travel and aggressive tread tires designed to grip any terrain.',
                'features': ['Full suspension', 'Knobby off-road tires', 'Hydraulic disc brakes', 'Reinforced frame'],
            },
            {
                'name': 'City Cruiser Pro', 'bike_type': 'city', 'price_per_hour': 1800, 'rating': 4.7,
                'frame': 'Steel Step-Through', 'gears': '7-Speed Shimano', 'brakes': 'V-Brake',
                'wheel_size': '26"', 'weight': '15 kg', 'max_load': '100 kg',
                'description': 'Designed for the everyday commute, the City Cruiser Pro combines comfort and practicality with an upright riding posture and built-in rear rack.',
                'features': ['Built-in rear rack', 'Comfort saddle', 'Fender included', 'Upright ergonomics'],
            },
            {
                'name': 'Hybrid Explorer', 'bike_type': 'hybrid', 'price_per_hour': 2200, 'rating': 4.8,
                'frame': 'Aluminum Alloy', 'gears': '21-Speed Shimano', 'brakes': 'Mechanical Disc',
                'wheel_size': '28"', 'weight': '11.8 kg', 'max_load': '110 kg',
                'description': "Can't decide between road and trail? The Hybrid Explorer gives you both, adapting to pavement, gravel, and light trails with equal ease.",
                'features': ['Dual-sport tires', 'Comfort saddle', 'Mounting points for rack', 'Versatile gearing'],
                'is_available': False,
            },
            {
                'name': 'Sprint Elite', 'bike_type': 'road', 'price_per_hour': 3500, 'rating': 5.0,
                'frame': 'Aero Carbon', 'gears': '24-Speed Shimano 105', 'brakes': 'Hydraulic Disc',
                'wheel_size': '700c', 'weight': '7.6 kg', 'max_load': '105 kg',
                'description': "Our top-tier road bike, built for competition. The Sprint Elite's aero frame cuts through wind resistance for race-day performance.",
                'features': ['Race-tuned geometry', 'Aero carbon wheels', 'Hydraulic disc brakes', 'Ultra-lightweight'],
            },
            {
                'name': 'Summit King', 'bike_type': 'mountain', 'price_per_hour': 2800, 'rating': 4.6,
                'frame': 'Aluminum Hardtail', 'gears': '21-Speed Shimano', 'brakes': 'Mechanical Disc',
                'wheel_size': '27.5"', 'weight': '12.4 kg', 'max_load': '115 kg',
                'description': 'A reliable hardtail mountain bike built for riders who want rugged dependability without the extra weight of full suspension.',
                'features': ['Lightweight hardtail', 'Responsive disc brakes', 'Off-road grip tires', 'Efficient climbing geometry'],
            },
            {
                'name': 'Junior Star', 'bike_type': 'kids', 'price_per_hour': 1200, 'rating': 4.9,
                'frame': 'Lightweight Steel', 'gears': '6-Speed', 'brakes': 'Coaster + Hand Brake',
                'wheel_size': '20"', 'weight': '9 kg', 'max_load': '50 kg',
                'description': 'Perfect for young riders building confidence, with optional training wheels and bright, fun styling kids love.',
                'features': ['Optional training wheels', 'Chain guard', 'Low step-through frame', 'Reflective details'],
            },
            {
                'name': 'Urban Glide', 'bike_type': 'city', 'price_per_hour': 1500, 'rating': 4.5,
                'frame': 'Steel Step-Through', 'gears': '7-Speed Shimano', 'brakes': 'V-Brake',
                'wheel_size': '26"', 'weight': '14.6 kg', 'max_load': '100 kg',
                'description': "Effortless, stylish, and practical. The step-through frame makes mounting easy, with fenders to keep you clean on damp streets.",
                'features': ['Step-through frame', 'Front & rear fenders', 'Chain guard', 'Comfort grips'],
                'is_available': False,
            },
        ]

        for data in bikes_data:
            features = data.pop('features')
            bike = Bike.objects.create(**data)
            for label in features:
                BikeFeature.objects.create(bike=bike, label=label)
            self.stdout.write(self.style.SUCCESS(f'Created bike: {bike.name}'))

        locations = [
            {'name': 'Main Depot — Owerri Central', 'address': 'Owerri Central, Imo State'},
            {'name': 'North Branch — Federal Housing', 'address': 'Federal Housing Estate, Owerri'},
            {'name': 'Campus Pickup — FUTO Gate', 'address': 'FUTO Main Gate, Owerri'},
        ]
        for loc in locations:
            PickupLocation.objects.create(**loc)
            self.stdout.write(self.style.SUCCESS(f"Created location: {loc['name']}"))

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
