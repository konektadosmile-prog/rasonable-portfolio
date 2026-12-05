from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from main.models import Hobby, Project, SiteProfile, Skill


class Command(BaseCommand):
    help = 'Seeds the database with Eldredge Prescie Lobaton Rasonable portfolio content.'

    def handle(self, *args, **options):
        profile, created = SiteProfile.objects.get_or_create(
            id=1,
            defaults={
                'full_name': 'Eldredge Prescie Lobaton Rasonable',
                'short_name': 'Eldredge Prescie',
                'monogram': 'EPR',
                'status_badge': 'Student · Learner & Explorer',
                'hero_heading': "Hello, I'm Eldredge Prescie.",
                'hero_subheading': 'A Student, Learner, and Explorer.',
                'hero_intro_primary': (
                    "Welcome to my personal portfolio! I'm Eldredge Prescie Lobaton Rasonable, "
                    "a student who enjoys discovering new things, exploring different interests, "
                    "and embracing opportunities to learn and grow. I believe that every experience, "
                    "whether big or small, helps shape who I am and allows me to become a better version of myself."
                ),
                'hero_intro_secondary': (
                    "I'm always curious, open to new challenges, and motivated to develop my knowledge "
                    "and abilities as I work toward my dreams and future goals."
                ),
                'profile_image': 'profile/eldredge_profile.jpg',
                'about_image': 'profile/about_lifestyle.jpg',
                'about_bio_1': (
                    "I am a student who is passionate about learning, personal development, and "
                    "discovering new opportunities. My journey as a student has taught me the importance "
                    "of dedication, responsibility, patience, and continuous improvement."
                ),
                'about_bio_2': (
                    "Through my education and everyday experiences, I continue to develop my knowledge, "
                    "strengthen my abilities, and become more confident in facing new challenges."
                ),
                'about_bio_3': (
                    "I believe that success comes from consistent effort, determination, and a willingness "
                    "to learn. My goal is to complete my studies, explore new possibilities, and build a "
                    "meaningful future. Every step forward brings me closer to becoming the person I aspire to be."
                ),
                'student_journey': (
                    "Every semester brings fresh challenges and lessons—teaching me discipline, curiosity, "
                    "and the joy of turning new knowledge into real creative and technical work."
                ),
                'personal_interests': (
                    "From strategic computer games and energetic badminton matches to mindful walks "
                    "and peaceful lakeside fishing, I value activities that keep life balanced."
                ),
                'future_aspirations': (
                    "My goal is to finish my studies with purpose, grow my craft in design and web "
                    "development, and build a meaningful future grounded in continuous learning."
                ),
                'phone': '09772182752',
                'email': 'konektadosmile@gmail.com',
                'facebook_url': 'https://facebook.com/',
                'instagram_url': 'https://instagram.com/',
                'github_url': 'https://github.com/',
                'linkedin_url': 'https://linkedin.com/',
            },
        )
        self.stdout.write(self.style.SUCCESS(f'SiteProfile {"created" if created else "already exists"}.'))

        hobbies_data = [
            {
                'title': 'Computer Games',
                'tag': 'Strategy & Focus',
                'description': (
                    'I enjoy playing computer games because they offer entertainment, excitement, '
                    'and opportunities to challenge myself. Gaming also encourages concentration, '
                    'strategic thinking, and problem-solving.'
                ),
                'image': 'hobbies/hobby_gaming.jpg',
                'icon_name': 'gamepad-2',
                'order': 1,
            },
            {
                'title': 'Badminton',
                'tag': 'Energy & Coordination',
                'description': (
                    'Badminton is one of my favorite physical activities. I enjoy playing friendly '
                    'matches, staying active, and improving my coordination, focus, and physical fitness.'
                ),
                'image': 'hobbies/hobby_badminton.jpg',
                'icon_name': 'activity',
                'order': 2,
            },
            {
                'title': 'Walking',
                'tag': 'Clarity & Outdoors',
                'description': (
                    'Walking allows me to relax, clear my mind, and appreciate the beauty of my '
                    'surroundings. It is a simple activity that helps me stay active while enjoying the outdoors.'
                ),
                'image': 'hobbies/hobby_walking.jpg',
                'icon_name': 'footprints',
                'order': 3,
            },
            {
                'title': 'Fishing',
                'tag': 'Patience & Nature',
                'description': (
                    'Fishing is a relaxing outdoor activity that allows me to connect with nature '
                    'and enjoy peaceful moments. I appreciate the experience of spending time outdoors '
                    'and enjoying the calmness of the environment.'
                ),
                'image': 'hobbies/hobby_fishing.jpg',
                'icon_name': 'waves',
                'order': 4,
            },
        ]

        for item in hobbies_data:
            Hobby.objects.update_or_create(title=item['title'], defaults=item)
        self.stdout.write(self.style.SUCCESS('Hobbies seeded (4).'))

        skills_data = [
            # Design & Creativity
            {
                'name': 'Figma',
                'category': Skill.CATEGORY_DESIGN,
                'tagline': 'Interface wireframing, editorial layouts & visual prototyping',
                'icon_name': 'layout-template',
                'order': 1,
            },
            {
                'name': 'Adobe Photoshop',
                'category': Skill.CATEGORY_DESIGN,
                'tagline': 'Photo retouching, visual composition & creative graphics',
                'icon_name': 'image',
                'order': 2,
            },
            {
                'name': 'Video Editing',
                'category': Skill.CATEGORY_DESIGN,
                'tagline': 'Visual storytelling, pacing, transitions & clean edits',
                'icon_name': 'film',
                'order': 3,
            },
            # Web Development
            {
                'name': 'Python',
                'category': Skill.CATEGORY_DEVELOPMENT,
                'tagline': 'Clean logic, problem-solving & backend scripting',
                'icon_name': 'terminal',
                'order': 1,
            },
            {
                'name': 'Django',
                'category': Skill.CATEGORY_DEVELOPMENT,
                'tagline': 'Full-stack web apps, ORM models, templates & admin tools',
                'icon_name': 'layers',
                'order': 2,
            },
            {
                'name': 'JavaScript',
                'category': Skill.CATEGORY_DEVELOPMENT,
                'tagline': 'Interactive UI behaviors, DOM transitions & smooth UX',
                'icon_name': 'braces',
                'order': 3,
            },
            {
                'name': 'HTML5',
                'category': Skill.CATEGORY_DEVELOPMENT,
                'tagline': 'Semantic structure, clean markup & accessible layouts',
                'icon_name': 'file-code',
                'order': 4,
            },
            {
                'name': 'CSS3',
                'category': Skill.CATEGORY_DEVELOPMENT,
                'tagline': 'Responsive grids, refined typography & purposeful motion',
                'icon_name': 'palette',
                'order': 5,
            },
        ]

        for item in skills_data:
            Skill.objects.update_or_create(name=item['name'], defaults=item)
        self.stdout.write(self.style.SUCCESS('Skills seeded (8).'))

        projects_data = [
            {
                'title': 'Personal Editorial Portfolio',
                'category': 'Web Design & Development',
                'short_description': (
                    'A refined personal website built with Django, SQLite, and vanilla JavaScript '
                    'to share my student journey, creative toolkit, hobbies, and future aspirations.'
                ),
                'detailed_description': (
                    'Designed with a modern editorial aesthetic pairing Playfair Display and Poppins, '
                    'this portfolio brings together a Django 5.0.4 backend, admin-managed content models, '
                    'responsive CSS Grid layouts, and smooth scroll-triggered interactions. Easily '
                    'update or replace this entry anytime through Django Admin.'
                ),
                'thumbnail': 'projects/project_portfolio.jpg',
                'tools_used': 'Python, Django, HTML5, CSS3, JavaScript',
                'project_url': '',
                'year': '2026',
                'is_featured': True,
                'order': 1,
            },
            {
                'title': 'Student Study & Goal Planner UI',
                'category': 'UI/UX Design Concept',
                'short_description': (
                    'A minimalist academic planner concept designed in Figma to organize weekly '
                    'courses, reading lists, and personal growth milestones with calm visual clarity.'
                ),
                'detailed_description': (
                    'Created as a design exploration for student productivity, this interface focuses '
                    'on generous whitespace, clear typography hierarchy, and distraction-free daily '
                    'check-ins. Ready to be swapped with future school projects via Django Admin.'
                ),
                'thumbnail': 'projects/project_ui_concept.jpg',
                'tools_used': 'Figma, Adobe Photoshop, UI Design',
                'project_url': '',
                'year': '2026',
                'is_featured': True,
                'order': 2,
            },
            {
                'title': 'Everyday Moments Visual Reel',
                'category': 'Creative Media & Editing',
                'short_description': (
                    'A curated creative editing study combining photography, thoughtful color grading, '
                    'and rhythmic transitions to capture outdoor walks and student life.'
                ),
                'detailed_description': (
                    'An ongoing visual storytelling exercise exploring framing, natural light, and '
                    'clean video pacing. This showcase card serves as a flexible template for upcoming '
                    'creative works, school presentations, and multimedia projects.'
                ),
                'thumbnail': 'projects/project_visual_reel.jpg',
                'tools_used': 'Video Editing, Adobe Photoshop, Visual Storytelling',
                'project_url': '',
                'year': '2026',
                'is_featured': True,
                'order': 3,
            },
        ]

        for item in projects_data:
            Project.objects.update_or_create(title=item['title'], defaults=item)
        self.stdout.write(self.style.SUCCESS('Projects seeded (3).'))

        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'konektadosmile@gmail.com', 'admin12345')
            self.stdout.write(self.style.SUCCESS('Default admin created (username: admin / pass: admin12345).'))
        else:
            self.stdout.write('Superuser "admin" already exists.')
