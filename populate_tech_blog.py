import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from blog.models import Category, Tag, Post, User, Poll, Choice

def populate():
    # 1. Get or create admin user
    admin_user = User.objects.filter(is_superuser=True).first()
    if not admin_user:
        admin_user = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')

    # 2. Tech Categories
    tech_categories = [
        'Smartphones', 'Laptops & Computers', 'Software & Apps', 
        'Artificial Intelligence', 'Gaming Gear'
    ]
    for cat_name in tech_categories:
        Category.objects.get_or_create(name=cat_name)

    # 3. Tags
    tech_tags = ['5G', 'AI', 'Apple', 'NVIDIA', 'Reviews', 'PCMasterRace']
    for tag_name in tech_tags:
        Tag.objects.get_or_create(name=tag_name)

    # 4. Poll
    poll, created = Poll.objects.get_or_create(
        question="Which tech trend are you most excited about for 2026?",
        is_active=True
    )
    if created:
        Choice.objects.create(poll=poll, choice_text="Generative AI Evolution")
        Choice.objects.create(poll=poll, choice_text="Foldable & Rollable Phones")
        Choice.objects.create(poll=poll, choice_text="AR/VR Mixed Reality")
        Choice.objects.create(poll=poll, choice_text="Quantum Computing Breakthroughs")

    # 5. Sample Posts
    posts_data = [
        {
            'title': 'The Rise of Personal AI: How Local Models are Changing Privacy',
            'content': 'Large language models are no longer confined to massive data centers. With the latest NPU breakthroughs from NVIDIA and Intel, users can now run sophisticated AI assistants directly on their laptops. This shift toward local AI promises enhanced privacy and lower latency...',
            'type': 'news',
            'category': 'Artificial Intelligence',
            'image': 'https://images.unsplash.com/photo-1677442136019-21780ecad995?auto=format&fit=crop&q=80&w=800',
        },
        {
            'title': 'iPhone 15 Pro Max Deep Dive: The Perfect Tech Tool?',
            'content': 'After six months of daily use, the iPhone 15 Pro Max remains the gold standard for mobile photography and efficiency. The switch to USB-C has been a game-changer for workflow, while the Action Button has proven more useful than we initially anticipated. Here is why it is still the phone to beat...',
            'type': 'review',
            'rating': 5,
            'category': 'Smartphones',
            'image': 'https://images.unsplash.com/photo-1696446701796-da61225697cc?auto=format&fit=crop&q=80&w=800',
        },
        {
            'title': 'Mastering VS Code: 10 Essential Extensions for Web Devs',
            'content': 'Visual Studio Code is the industry standard for a reason. But the real power lies in its extension ecosystem. In this guide, we break down top 10 extensions that will double your productivity—from advanced linting to AI-powered pair programming with Copilot...',
            'type': 'tutorial',
            'category': 'Software & Apps',
            'image': 'https://images.unsplash.com/photo-1542831371-29b0f74f9713?auto=format&fit=crop&q=80&w=800',
        }
    ]

    for data in posts_data:
        cat = Category.objects.get(name=data['category'])
        post, created = Post.objects.get_or_create(
            title=data['title'],
            defaults={
                'content': data['content'],
                'post_type': data['type'],
                'rating': data.get('rating', 0),
                'image_url': data['image'],
                'author': admin_user,
                'category': cat,
            }
        )
        if created:
            print(f"Created post: {post.title}")

if __name__ == '__main__':
    populate()
    print("Populating complete!")
