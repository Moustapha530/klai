from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from apps.user.models import User

class TestHealthCheckView(SimpleTestCase):
    def test_health_check_endpoint_return_success_code(self) -> None:
        response = self.client.get(reverse('home:health_check'))
        self.assertEqual(response.status_code, 200, 'Health check can\'t be reached.')
        
class TestHomePage(TestCase):
    def test_home_page_endpoint_return_success_code(self) -> None:
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        
    def test_home_page_uses_correct_template(self) -> None:
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'home/index.html')
        
    def test_home_page_template_link_profile_when_user_authenticated(self):
        User.objects.create_user(email='testemail@example.com', name='testname', password='password123')
        self.client.login(email='testemail@example.com', password='password123')
        
        response = self.client.get('/')
        self.assertContains(
            response,
            'href="/store/"'
        )
        
    def test_home_page_template_not_link_profile_when_user_unauthenticated(self) -> None:
        response = self.client.get('/')
        self.assertNotContains(
            response,
            'href="/store/"'
        )