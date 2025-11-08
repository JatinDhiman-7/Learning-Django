from django import forms
from SMS.models import*
class StudentForm(forms.ModelForm):
  class Meta:
    model=Student
    fields='__all__' #['name','age']

  def __int__(self,*args,**kwargs):
    super().__init__(*args,**kwargs)
    for field in self.fields.values():
      field.widget.attrs['placeholder']='Enter'+field.label+'*'

class PaymentDetailsForm(forms.ModelForm):
  class Meta:
    model=PaymentDetails
    fields='__all__'
