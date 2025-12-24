from product.models import Product, Order
from django import forms

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = (
            'title',
            'description',
            'price',
            'quantity',
            'image',
            'category',
        )

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise forms.ValidationError("Narx 0 dan katta bo‘lishi kerak")
        return price

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity < 1:
            raise forms.ValidationError("Miqdor kamida 1 bo‘lishi kerak")
        return quantity

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image and image.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Rasm hajmi 2MB dan oshmasligi kerak")
        return image

    def clean(self):
        cleaned_data = super().clean()
        title = cleaned_data.get('title')
        category = cleaned_data.get('category')

        if title and category:
            if Product.objects.filter(
                title__iexact=title,
                category=category
            ).exists():
                raise forms.ValidationError(
                    "Bu category da bunday product allaqachon mavjud"
                )

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = (
            'product',
            'user',
            'quantity'
        )

    def clean_count(self):
        count = self.cleaned_data.get('count')
        if count < 1:
            raise forms.ValidationError("Kamida 1 bo‘lishi kerak")
        return count

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        count = cleaned_data.get('count')

        if product and count:
            if count > product.quantity:
                raise forms.ValidationError(
                    f"Omborda faqat {product.quantity} dona bor"
                )
