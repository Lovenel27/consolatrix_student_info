from django.test import TestCase
from .models import Student

class StudentModelTest(TestCase):
    def test_create_student(self):
        s = Student.objects.create(student_id='S001', first_name='Jane', last_name='Doe')
        self.assertEqual(str(s), 'S001 - Jane Doe')
