from django.db import models


# Promotion model - represents discount offers that can be applied to products
class Promotion(models.Model):
    # Short description of the promotion (e.g. "Summer Sale 20% OFF")
    description = models.CharField(max_length=255)
    
    # Discount percentage (e.g. 0.20 = 20%)
    discount = models.FloatField()  # Better to use DecimalField in real projects
    
    created_at = models.DateTimeField(auto_now_add=True)  # When promotion was created

    def __str__(self):
        return self.description

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Promotion"
        verbose_name_plural = "Promotions"


# Collection model - groups products (e.g. "Summer Collection", "Electronics")
class Collection(models.Model):
    # Name of the collection
    title = models.CharField(max_length=255)
    
    # Optional: one featured product shown on collection page
    featured_product = models.ForeignKey(
        'Product',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='featured_in_collections'
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']


# Product model - core item that can be sold
class Product(models.Model):
    # SKU (Stock Keeping Unit) - unique identifier (commented out, can be enabled)
    # sku = models.CharField(max_length=100, primary_key=True)
    
    title = models.CharField(max_length=255)                    # Product name
    slug = models.SlugField()
    description = models.TextField(blank=True)                  # Detailed description
    unit_price = models.DecimalField(max_digits=6, decimal_places=2) # Price with 2 decimal places
    inventory = models.IntegerField(default=0)                  # Stock quantity
    last_update = models.DateTimeField(auto_now=True)           # Last time product was modified
    # test_field = models.CharField(max_length=10, blank=True)
    is_active = models.BooleanField(default=True)
    
    # Which collection this product belongs to
    collection = models.ForeignKey(
        Collection,
        on_delete=models.PROTECT,           # Prevent deleting collection if products exist
        related_name='products',
        null=True,
        blank=True
    )
    
    # Many promotions can apply to one product
    promotions = models.ManyToManyField(Promotion, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']
        verbose_name = "Product"
        verbose_name_plural = "Products"


# Customer model - buyer / registered user
class Customer(models.Model):
    MEMBERSHIP_BRONZE = 'B'
    MEMBERSHIP_SILVER = 'S'
    MEMBERSHIP_GOLD = 'G'

    MEMBERSHIP_CHOICES = [
        (MEMBERSHIP_BRONZE, 'Bronze'),
        (MEMBERSHIP_SILVER, 'Silver'),
        (MEMBERSHIP_GOLD, 'Gold'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=255, unique=True)
    phone = models.CharField(max_length=20, unique=True, blank=True, null=True)
    birth_date = models.DateField(null=True, blank=True)
    
    # Customer loyalty level
    membership = models.CharField(
        max_length=1,
        choices=MEMBERSHIP_CHOICES,
        default=MEMBERSHIP_BRONZE
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        db_table = 'store_customers'
        indexes = [
            models.Index(fields=['last_name', 'first_name'])
        ]


        # ordering = ['last_name', 'first_name']
        # verbose_name = "Customer"
        # verbose_name_plural = "Customers"


# Order model - customer's purchase
class Order(models.Model):
    PAYMENT_STATUS_PENDING = 'P'
    PAYMENT_STATUS_COMPLETE = 'C'
    PAYMENT_STATUS_FAILED = 'F'

    PAYMENT_STATUS_CHOICES = [
        (PAYMENT_STATUS_PENDING, 'Pending'),
        (PAYMENT_STATUS_COMPLETE, 'Complete'),
        (PAYMENT_STATUS_FAILED, 'Failed'),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name='orders'
    )
    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(
        max_length=1,
        choices=PAYMENT_STATUS_CHOICES,
        default=PAYMENT_STATUS_PENDING
    )

    def __str__(self):
        return f"Order #{self.id} - {self.customer}"

    class Meta:
        ordering = ['-placed_at']


# OrderItem model - line item in an order (which product, how many)
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.PROTECT, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)  # Price at time of order

    def __str__(self):
        return f"{self.quantity} × {self.product.title}"

    class Meta:
        ordering = ['order']


# Address model - customer's delivery address(es)
class Address(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='addresses'
    )
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    # Optional but recommended fields
    postal_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, default='Uzbekistan')

    def __str__(self):
        return f"{self.street}, {self.city}"

    class Meta:
        ordering = ['city', 'street']


# Cart model - shopping cart for non-logged-in or logged-in users
class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart #{self.id} ({self.created_at.date()})"


# CartItem model - item inside the shopping cart
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)  # Fixed typo: quntity → quantity

    def __str__(self):
        return f"{self.quantity} × {self.product.title} in Cart #{self.cart.id}"

    class Meta:
        unique_together = ['cart', 'product']  # One product only once per cart