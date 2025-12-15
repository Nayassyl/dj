from django import forms

# Форма ТОЛЬКО для добавления товара (кнопка Add to cart)
class CartAddProductForm(forms.Form):
    quantity = forms.IntegerField(
        min_value=1,
        initial=1,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "style": "width: 90px;"
        })
    )
    update = forms.BooleanField(required=False, initial=False, widget=forms.HiddenInput)


# Форма ТОЛЬКО для изменения количества в корзине (auto-submit)
class CartUpdateProductForm(forms.Form):
    quantity = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "style": "width: 80px; display: inline-block;",
            "onchange": "this.form.submit();"   # ✅ ТОЛЬКО ЗДЕСЬ
        })
    )
    update = forms.BooleanField(
        required=False,
        initial=True,
        widget=forms.HiddenInput
    )
