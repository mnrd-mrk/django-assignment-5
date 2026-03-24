from django.db import models
from django.contrib.auth.models import User
from cryptography.fernet import Fernet
import os


# Generate or load encryption key - use a consistent key for reproducibility
# In production, this should be stored in environment variables
def get_encryption_key():
    key_env = os.environ.get('EMPLOYEE_ENCRYPTION_KEY')
    if key_env:
        return key_env.encode() if isinstance(key_env, str) else key_env
    # Generate a new key if not set
    return Fernet.generate_key()


class EncryptedField(models.BinaryField):
    """Custom field that encrypts data at rest using AES-256 (Fernet)"""
    
    def __init__(self, *args, **kwargs):
        kwargs['editable'] = True
        super().__init__(*args, **kwargs)
        self._cipher_suite = None
    
    @property
    def cipher_suite(self):
        if self._cipher_suite is None:
            key = get_encryption_key()
            self._cipher_suite = Fernet(key)
        return self._cipher_suite
    
    def get_prep_value(self, value):
        if value is None:
            return None
        if isinstance(value, bytes):
            value = value.decode('utf-8')
        # Encrypt the value before storing in database
        encrypted = self.cipher_suite.encrypt(str(value).encode())
        return encrypted
    
    def from_db_value(self, value, expression, connection):
        if value is None:
            return None
        try:
            # Decrypt the value when retrieving from database
            decrypted = self.cipher_suite.decrypt(value)
            return decrypted.decode('utf-8')
        except Exception:
            return None
    
    def to_python(self, value):
        if value is None:
            return None
        if isinstance(value, str):
            return value
        try:
            decrypted = self.cipher_suite.decrypt(value)
            return decrypted.decode('utf-8')
        except Exception:
            return None


class EmployeeRecord(models.Model):
    employee_name = models.CharField(max_length=255)
    department = models.CharField(max_length=255)
    bank_account_number = EncryptedField()
    annual_salary = EncryptedField()
    added_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.employee_name} - {self.department}"

    class Meta:
        verbose_name = "Employee Record"
        verbose_name_plural = "Employee Records"
