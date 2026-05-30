from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from .forms import PatientForm


def generate_health_remark(
    glucose,
    haemoglobin,
    cholesterol
):

    if glucose > 180 and cholesterol > 240:
        return "High Diabetes and Cholesterol Risk"

    elif glucose > 180:
        return "High Diabetes Risk"

    elif cholesterol > 240:
        return "High Cholesterol Risk"

    elif haemoglobin < 10:
        return "Possible Anemia"

    else:
        return "Normal Health Condition"
    
def index(request):

    patients = Patient.objects.all()

    return render(request, 'index.html', {
        'patients': patients
    })




def add_patient(request):

    form = PatientForm(request.POST or None)

    if form.is_valid():

        patient = form.save(commit=False)

        patient.remarks = generate_health_remark(
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol
        )

        patient.save()

        return redirect('index')

    return render(request, 'add_patient.html', {
        'form': form
    })




def update_patient(request, id):

    patient = get_object_or_404(
        Patient,
        id=id
    )

    form = PatientForm(
        request.POST or None,
        instance=patient
    )

    if form.is_valid():

        patient = form.save(commit=False)

        patient.remarks = generate_health_remark(
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol
        )

        patient.save()

        return redirect('index')

    return render(
        request,
        'update_patient.html',
        {
            'form': form
        }
    )

def delete_patient(request, id):

    patient = get_object_or_404(Patient, id=id)

    patient.delete()

    return redirect('index')