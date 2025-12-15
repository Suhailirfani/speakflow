"""
Management command to seed initial courses for SpeakFlow Global
Run: python manage.py seed_courses
"""
from django.core.management.base import BaseCommand
from courses.models import Course


class Command(BaseCommand):
    help = 'Seeds the database with initial course data'

    def handle(self, *args, **options):
        courses_data = [
            {
                'name': 'Beginner Spoken English',
                'slug': 'beginner-spoken-english',
                'level': 'beginner',
                'duration': '12 weeks',
                'short_description': 'Perfect for absolute beginners who want to start their English learning journey from scratch.',
                'full_description': '''This course is designed for absolute beginners who have little or no knowledge of English. 
                You'll learn the fundamentals of English communication, basic vocabulary, simple sentence structures, and essential 
                grammar. By the end of this course, you'll be able to introduce yourself, engage in simple conversations, and 
                understand basic English instructions.''',
                'key_features': '''Daily conversation practice\nBasic grammar and vocabulary\nPronunciation training\nSimple reading and writing\nConfidence building exercises\nInteractive group activities''',
                'target_audience': 'Absolute beginners, Adults with no English background',
                'is_available': True,
                'is_featured': True,
            },
            {
                'name': 'Basic Spoken English',
                'slug': 'basic-spoken-english',
                'level': 'basic',
                'duration': '12 weeks',
                'short_description': 'Build a solid foundation in English communication with structured learning and practical exercises.',
                'full_description': '''This foundational course helps you build a strong base in English communication. You'll learn 
                essential grammar rules, expand your vocabulary, and practice speaking in various everyday situations. The course focuses 
                on developing your confidence and fluency in basic English conversations.''',
                'key_features': '''Grammar fundamentals\nVocabulary building\nConversation practice\nListening comprehension\nBasic writing skills\nReal-life scenarios''',
                'target_audience': 'Beginners with basic English knowledge, Working professionals, Students',
                'is_available': True,
                'is_featured': True,
            },
            {
                'name': 'Intermediate Spoken English',
                'slug': 'intermediate-spoken-english',
                'level': 'intermediate',
                'duration': '16 weeks',
                'short_description': 'Enhance your English communication skills with advanced grammar, complex conversations, and professional language use.',
                'full_description': '''Take your English to the next level with our intermediate course. You'll master complex grammar 
                structures, engage in detailed discussions, and learn to express your thoughts clearly. This course prepares you for 
                professional and academic communication while building your confidence in various contexts.''',
                'key_features': '''Advanced grammar structures\nComplex conversations\nProfessional communication\nPresentation skills\nDebate and discussion\nWritten communication''',
                'target_audience': 'Intermediate learners, Working professionals, College students',
                'is_available': True,
                'is_featured': True,
            },
            {
                'name': 'Advanced Spoken English',
                'slug': 'advanced-spoken-english',
                'level': 'advanced',
                'duration': '20 weeks',
                'short_description': 'Master advanced English communication with fluency, accuracy, and professional excellence.',
                'full_description': '''This advanced course is designed for learners who want to achieve fluency and accuracy in English. 
                You'll refine your communication skills, master nuanced expressions, and develop the ability to communicate effectively 
                in professional and academic settings. Perfect for those aiming for excellence in English communication.''',
                'key_features': '''Fluency development\nAdvanced vocabulary and idioms\nProfessional presentations\nCritical thinking discussions\nWriting excellence\nCultural context and nuances''',
                'target_audience': 'Advanced learners, Professionals, Academic students',
                'is_available': True,
                'is_featured': True,
            },
            {
                'name': 'Students Online (Class 1 – Plus Two)',
                'slug': 'students-online',
                'level': 'students',
                'duration': 'Academic year',
                'short_description': 'Comprehensive English training for school students from Class 1 to Plus Two, aligned with academic curriculum.',
                'full_description': '''Specially designed for school students, this course helps improve English communication skills 
                while supporting academic performance. The curriculum is aligned with school standards and focuses on both conversational 
                English and academic English. Students gain confidence in speaking, reading, writing, and comprehension.''',
                'key_features': '''Curriculum-aligned content\nAge-appropriate learning\nGrammar and vocabulary\nReading comprehension\nWriting skills\nSpeaking confidence\nExam preparation''',
                'target_audience': 'School students (Class 1 to Plus Two), Parents looking for academic support',
                'is_available': True,
                'is_featured': True,
            },
            {
                'name': "Mothers' Magic Program",
                'slug': 'mothers-magic-program',
                'level': 'mothers',
                'duration': '12 weeks',
                'short_description': 'A special program designed for mothers to learn English communication in a supportive, flexible environment.',
                'full_description': '''This unique program is crafted especially for mothers who want to learn English while managing 
                their household responsibilities. The course offers flexible timings, supportive learning environment, and focuses on 
                practical English needed for daily life, children's education support, and personal growth.''',
                'key_features': '''Flexible schedule\nSupportive learning environment\nPractical daily English\nChildren education support\nConfidence building\nInteractive sessions\nPeer learning''',
                'target_audience': 'Mothers, Homemakers, Women seeking personal growth',
                'is_available': True,
                'is_featured': True,
            },
        ]

        created_count = 0
        updated_count = 0

        for course_data in courses_data:
            course, created = Course.objects.update_or_create(
                slug=course_data['slug'],
                defaults=course_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created: {course.name}')
                )
            else:
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(f'↻ Updated: {course.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\nCompleted! Created: {created_count}, Updated: {updated_count} courses'
            )
        )

