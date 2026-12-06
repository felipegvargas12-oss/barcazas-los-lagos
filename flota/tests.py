from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Embarcacion


class EmbarcacionAccessTests(TestCase):
    def setUp(self):
        self.embarcacion = Embarcacion.objects.create(
            nombre='Barcaza de prueba',
            matricula='BLS-1000',
            capacidad_pasajeros=100,
            capacidad_vehicular=20,
            activo=True,
        )
        self.management_urls = [
            reverse('flota:crear_embarcacion'),
            reverse('flota:editar_embarcacion', args=[self.embarcacion.pk]),
            reverse('flota:eliminar_embarcacion', args=[self.embarcacion.pk]),
        ]

    def test_anonymous_user_can_view_list_without_management_controls(self):
        response = self.client.get(reverse('flota:lista_embarcaciones'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.embarcacion.nombre)
        self.assertNotContains(response, 'Nueva embarcación')
        self.assertNotContains(response, 'Editar')
        self.assertNotContains(response, 'Eliminar')

    def test_anonymous_user_is_redirected_from_management_views(self):
        for url in self.management_urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)

    def test_authenticated_non_staff_user_is_redirected_from_management_views(self):
        user = User.objects.create_user(username='pasajero', password='test-password')
        self.client.force_login(user)

        for url in self.management_urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)

    def test_staff_user_can_create_edit_and_delete_embarcation(self):
        staff_user = User.objects.create_user(
            username='operador',
            password='test-password',
            is_staff=True,
        )
        self.client.force_login(staff_user)

        list_response = self.client.get(reverse('flota:lista_embarcaciones'))
        self.assertContains(list_response, 'Nueva embarcación')
        self.assertContains(list_response, 'Editar')
        self.assertContains(list_response, 'Eliminar')

        create_response = self.client.post(
            reverse('flota:crear_embarcacion'),
            {
                'nombre': 'Barcaza nueva',
                'matricula': 'BLS-2000',
                'capacidad_pasajeros': 120,
                'capacidad_vehicular': 25,
                'activo': 'on',
            },
        )
        self.assertRedirects(create_response, reverse('flota:lista_embarcaciones'))
        creada = Embarcacion.objects.get(matricula='BLS-2000')
        self.assertEqual(creada.nombre, 'Barcaza nueva')

        edit_response = self.client.post(
            reverse('flota:editar_embarcacion', args=[creada.pk]),
            {
                'nombre': 'Barcaza actualizada',
                'matricula': 'BLS-2001',
                'capacidad_pasajeros': 150,
                'capacidad_vehicular': 30,
                'activo': 'on',
            },
        )
        self.assertRedirects(edit_response, reverse('flota:lista_embarcaciones'))
        creada.refresh_from_db()
        self.assertEqual(creada.nombre, 'Barcaza actualizada')
        self.assertEqual(creada.matricula, 'BLS-2001')

        delete_response = self.client.post(
            reverse('flota:eliminar_embarcacion', args=[creada.pk]),
        )
        self.assertRedirects(delete_response, reverse('flota:lista_embarcaciones'))
        self.assertFalse(Embarcacion.objects.filter(pk=creada.pk).exists())
