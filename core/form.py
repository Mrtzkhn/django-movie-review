from django import forms


class SearchForm(forms.Form):
    ORDER_CHOICES = [
        # ('name', 'value')
        ('', 'Choose...'),  # Placeholder
        ('-release_year', 'Newest (Release Date)'),
        ('-IMDb', 'IMDb Score (High to Low)'),
        ('-review_count', 'Most Comments'),
    ]

    type = forms.CharField(
        label='Type',
        widget=forms.TextInput(attrs={'value': '', 'id': 'type-field'})

    )

    name = forms.CharField(
        label='Name',
    )

    order_by = forms.ChoiceField(
        choices=ORDER_CHOICES,
        label='Order',
    )

    director = forms.CharField(
        label='Director',
    )

    year_start = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'value': '1888', 'id': 'year-start-input'})
    )

    year_end = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'value': '2024', 'id': 'year-end-input'})
    )

    rate_start = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'value': '1.0', 'id': 'rate-start-input'})
    )

    rate_end = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'value': '10.0', 'id': 'rate-end-input'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)  # Call the parent class's constructor
        for field in self.fields.values():
            field.required = False  # Make the field optional
            field.widget.attrs['class'] = (field.widget.attrs.get('class', '') +
                                           ' text-inputTextColor focus:outline-none border border-inputBorderColor '
                                           'focus:border-inputFocusColor font-normal h-9 rounded '
                                           'pl-3 bg-inputColor w-full')
