from mongoengine import Document, EmbeddedDocument, fields
from datetime import datetime

# ------------------------------
# 👩‍⚕️ PATIENTS
# ------------------------------
class Patient(Document):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other')
    )
    
    user_id = fields.StringField(max_length=100, null=True, blank=True)  # Reference to Django User
    first_name = fields.StringField(max_length=100, required=True)
    age = fields.IntField(min_value=0, required=True)
    gender = fields.StringField(max_length=1, choices=GENDER_CHOICES, required=True)
    phone_number = fields.StringField(max_length=15, null=True)  # Removed unique constraint
    email = fields.EmailField(null=True)  # Removed unique constraint
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'patients',
        'ordering': ['first_name']
    }
    
    def __str__(self):
        return f"{self.first_name}"


class MemberPatient(Document):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other')
    )
    
    owner = fields.ReferenceField(Patient, required=True)
    first_name = fields.StringField(max_length=100, required=True)
    age = fields.IntField(min_value=0, required=True)
    gender = fields.StringField(max_length=1, choices=GENDER_CHOICES, required=True)
    phone_number = fields.StringField(max_length=15, unique=True, null=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'member_patients',
        'ordering': ['first_name']
    }
    
    def __str__(self):
        return f"{self.first_name} (Member of {self.owner.first_name})"


# ------------------------------
# 👨‍⚕️ CONSULTATIONS & TIMESLOTS
# ------------------------------
class Consultation(Document):
    docname = fields.StringField(max_length=255, required=True)
    specialization = fields.StringField(max_length=255, null=True)
    price = fields.DecimalField(min_value=0, precision=2, required=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'consultations',
        'ordering': ['docname']
    }
    
    def __str__(self):
        return f"{self.docname} - ₹{self.price}"


class ConsultTimeSlot(Document):
    doctor = fields.ReferenceField(Consultation, required=True)
    date = fields.DateField(required=True)
    start_time = fields.DateTimeField(required=True)
    end_time = fields.DateTimeField(required=True)
    max_patients = fields.IntField(min_value=1, null=True)
    unlimited_patients = fields.BooleanField(default=True)
    available_slots = fields.IntField(min_value=0, null=True)
    booked_slots = fields.IntField(min_value=0, default=0)
    available = fields.BooleanField(default=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'consult_timeslots',
        'ordering': ['date', 'start_time'],
        'indexes': [
            ('doctor', 'date', 'start_time', 'end_time')  # Compound index for uniqueness
        ]
    }
    
    def save(self, *args, **kwargs):
        if not self.unlimited_patients:
            if self.available_slots is None:
                self.available_slots = self.max_patients - self.booked_slots
            self.available = self.available_slots > 0
        else:
            self.available_slots = None
            self.available = True
        super().save(*args, **kwargs)
    
    def __str__(self):
        status = "Unlimited" if self.unlimited_patients else f"{self.available_slots} available"
        return f"{self.doctor.docname} — {self.date} {self.start_time.time()}-{self.end_time.time()} ({status})"


# ------------------------------
# 🧪 TESTS & TIMESLOTS
# ------------------------------
class Test(Document):
    name = fields.StringField(max_length=255, required=True)
    description = fields.StringField(null=True)
    price = fields.DecimalField(min_value=0, precision=2, required=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'tests',
        'ordering': ['name']
    }
    
    def __str__(self):
        return f"{self.name} - ₹{self.price}"


class TimeSlot(Document):
    date = fields.DateField(required=True)
    start_time = fields.DateTimeField(required=True)
    end_time = fields.DateTimeField(required=True)
    max_patients = fields.IntField(min_value=1, null=True)
    unlimited_patients = fields.BooleanField(default=True)
    available_slots = fields.IntField(min_value=0, null=True)
    booked_slots = fields.IntField(min_value=0, default=0)
    available = fields.BooleanField(default=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'timeslots',
        'ordering': ['date', 'start_time'],
        'indexes': [
            ('date', 'start_time', 'end_time')  # Compound index for uniqueness
        ]
    }
    
    def save(self, *args, **kwargs):
        if not self.unlimited_patients:
            if self.available_slots is None:
                self.available_slots = self.max_patients - self.booked_slots
            self.available = self.available_slots > 0
        else:
            self.available_slots = None
            self.available = True
        super().save(*args, **kwargs)
    
    def __str__(self):
        status = "Unlimited" if self.unlimited_patients else f"{self.available_slots} available"
        return f"{self.date} {self.start_time.time()}-{self.end_time.time()} ({status})"


# ------------------------------
# 🛒 CART SYSTEM (Unified for Consult & Test)
# ------------------------------
class Cart(Document):
    patient = fields.ReferenceField(Patient, required=True, unique=True)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'carts'
    }
    
    def save(self, *args, **kwargs):
        self.updated_at = datetime.utcnow()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Cart of {self.patient.first_name}"


class CartItem(Document):
    ITEM_TYPE_CHOICES = (
        ('consult', 'Consultation'),
        ('test', 'Test')
    )
    
    cart = fields.ReferenceField(Cart, required=True)
    item_type = fields.StringField(max_length=10, choices=ITEM_TYPE_CHOICES, required=True)
    consult = fields.ReferenceField(Consultation, null=True)
    test = fields.ReferenceField(Test, null=True)
    quantity = fields.IntField(min_value=1, default=1)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'cart_items',
        'indexes': [
            ('cart', 'consult', 'test')  # Compound index for uniqueness
        ]
    }
    
    def __str__(self):
        item_name = self.consult.docname if self.item_type == "consult" else self.test.name
        return f"{item_name} x {self.quantity}"