from django.db import models


class SiteProfile(models.Model):
    full_name = models.CharField(max_length=160, default='Eldredge Prescie Lobaton Rasonable')
    short_name = models.CharField(max_length=80, default='Eldredge Prescie')
    monogram = models.CharField(max_length=10, default='EPR')
    status_badge = models.CharField(
        max_length=120,
        default='Student · Always Learning & Exploring',
    )

    hero_heading = models.CharField(max_length=160, default="Hello, I'm Eldredge Prescie.")
    hero_subheading = models.CharField(max_length=160, default='A Student, Learner, and Explorer.')
    hero_intro_primary = models.TextField(
        default=(
            "Welcome to my personal portfolio! I'm Eldredge Prescie Lobaton Rasonable, "
            "a student who enjoys discovering new things, exploring different interests, "
            "and embracing opportunities to learn and grow. I believe that every experience, "
            "whether big or small, helps shape who I am and allows me to become a better version of myself."
        )
    )
    hero_intro_secondary = models.TextField(
        default=(
            "I'm always curious, open to new challenges, and motivated to develop my knowledge "
            "and abilities as I work toward my dreams and future goals."
        )
    )

    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    about_image = models.ImageField(upload_to='profile/', blank=True, null=True)

    about_bio_1 = models.TextField(
        default=(
            "I am a student who is passionate about learning, personal development, and "
            "discovering new opportunities. My journey as a student has taught me the importance "
            "of dedication, responsibility, patience, and continuous improvement."
        )
    )
    about_bio_2 = models.TextField(
        default=(
            "Through my education and everyday experiences, I continue to develop my knowledge, "
            "strengthen my abilities, and become more confident in facing new challenges."
        )
    )
    about_bio_3 = models.TextField(
        default=(
            "I believe that success comes from consistent effort, determination, and a willingness "
            "to learn. My goal is to complete my studies, explore new possibilities, and build a "
            "meaningful future. Every step forward brings me closer to becoming the person I aspire to be."
        )
    )

    student_journey = models.TextField(
        default=(
            "Building a strong academic foundation through curiosity, discipline, and hands-on "
            "exploration across creative design and modern web technologies."
        )
    )
    personal_interests = models.TextField(
        default=(
            "Balancing digital creativity and strategic gaming with active sports like badminton, "
            "mindful walks outdoors, and peaceful lakeside fishing."
        )
    )
    future_aspirations = models.TextField(
        default=(
            "Completing my studies with purpose, mastering practical creative and technical skills, "
            "and crafting meaningful digital experiences that make a positive impact."
        )
    )

    phone = models.CharField(max_length=40, default='09772182752')
    email = models.EmailField(default='konektadosmile@gmail.com')

    facebook_url = models.URLField(blank=True, default='https://facebook.com/')
    instagram_url = models.URLField(blank=True, default='https://instagram.com/')
    github_url = models.URLField(blank=True, default='https://github.com/')
    linkedin_url = models.URLField(blank=True, default='https://linkedin.com/')

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Profile'
        verbose_name_plural = 'Site Profile'

    def __str__(self):
        return self.full_name


class Hobby(models.Model):
    title = models.CharField(max_length=100)
    tag = models.CharField(max_length=60, blank=True, help_text='Short editorial label, e.g. Strategy & Focus')
    description = models.TextField()
    image = models.ImageField(upload_to='hobbies/', blank=True, null=True)
    icon_name = models.CharField(max_length=50, default='sparkles', help_text='Lucide icon name')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
        verbose_name_plural = 'Hobbies'

    def __str__(self):
        return self.title


class Skill(models.Model):
    CATEGORY_DESIGN = 'design'
    CATEGORY_DEVELOPMENT = 'development'
    CATEGORY_CHOICES = [
        (CATEGORY_DESIGN, 'Design & Creativity'),
        (CATEGORY_DEVELOPMENT, 'Web Development'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default=CATEGORY_DEVELOPMENT)
    tagline = models.CharField(
        max_length=140,
        blank=True,
        help_text='Short descriptor of how this tool is used (no fabricated percentages).',
    )
    icon_name = models.CharField(max_length=50, default='code-2', help_text='Lucide icon name')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['category', 'order', 'id']

    def __str__(self):
        return f'{self.name} ({self.get_category_display()})'


class Project(models.Model):
    title = models.CharField(max_length=140)
    category = models.CharField(max_length=80, default='Creative Project')
    short_description = models.TextField()
    detailed_description = models.TextField(
        blank=True,
        help_text='Optional extended story shown inside the project preview modal.',
    )
    thumbnail = models.ImageField(upload_to='projects/', blank=True, null=True)
    tools_used = models.CharField(
        max_length=240,
        help_text='Comma-separated list of technologies or tools, e.g. Django, HTML5, CSS3, Figma',
    )
    project_url = models.URLField(blank=True, help_text='Optional live URL')
    year = models.CharField(max_length=12, default='2026')
    is_featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return self.title

    @property
    def tools_list(self):
        return [tool.strip() for tool in self.tools_used.split(',') if tool.strip()]


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} — {self.subject}'
