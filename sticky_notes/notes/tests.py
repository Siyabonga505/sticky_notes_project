from django.test import TestCase
from django.urls import reverse
from .models import Note

# Create your test here
class NoteModelTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(title="Test Note", content="Test content")

    def test_note_creation(self):
        self.assertEqual(self.note.title, "Test Note")
        self.assertEqual(self.note.content, "Test content")
        self.assertEqual(str(self.note), "Test Note")

class NoteViewTests(TestCase):
    def setUp(self):
        self.note = Note.objects.create(title="View Test", content="View content")

    def test_note_list_view(self):
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.note.title)

    def test_note_detail_view(self):
        response = self.client.get(reverse('note_detail', args=[self.note.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.note.content)

    def test_note_create_view(self):
        response = self.client.post(reverse('note_create'), {
            'title': 'New Note',
            'content': 'New content',
        })

        self.assertEqual(response.status_code, 302)  # Redirecting after success
        self.assertTrue(Note.objects.filter(title='New Note').exists())
    def test_note_update_view(self):
        response = self.client.post(reverse('note_update', args=[self.note.pk]), {
            'title': 'Updated Note',
            'content': 'Updated content',
        })
        self.assertEqual(response.status_code, 302)
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, 'Updated Note')
    def test_note_delete_view(self):
        response = self.client.post(reverse('note_delete', args=[self.note.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())