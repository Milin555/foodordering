from django.db import models
import uuid
# Create your models here.


class BaseModel(models.Model):
    uid = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Product(BaseModel):
    product_name = models.CharField(max_length=255)
    product_slug = models.SlugField(max_length=255, unique=True)
    product_description = models.TextField()
    product_price = models.DecimalField(default=0, max_digits=10, decimal_places=2)
    product_demo_price = models.DecimalField(default=0, max_digits=10, decimal_places=2)
    quantity = models.IntegerField(null=True, blank=True)


class ProductMetaInformation(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='metainformation')
    product_measuring = models.CharField(max_length=255, null=True, blank=True, choices=[('kg', 'kg'), ('gm', 'gm'), ('ltr', 'ltr'), ('ml', 'ml'), ('pcs', 'pcs')])
    product_quantity = models.CharField(null=True, blank=True)
    is_restrict = models.BooleanField(default=False)
    restrict_quantity = models.IntegerField(null=True, blank=True)


class ProductImages(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    product_images = models.ImageField(upload_to='products')
   


