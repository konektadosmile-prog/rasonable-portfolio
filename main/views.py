from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import Hobby, Project, SiteProfile, Skill


def home(request):
    profile = SiteProfile.objects.first()
    hobbies = Hobby.objects.all()
    design_skills = Skill.objects.filter(category=Skill.CATEGORY_DESIGN)
    dev_skills = Skill.objects.filter(category=Skill.CATEGORY_DEVELOPMENT)
    projects = Project.objects.filter(is_featured=True)

    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest'

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_msg = form.save()
            success_text = (
                f"Thank you, {contact_msg.full_name}! Your message has been received. "
                "I'll get back to you as soon as possible."
            )
            if is_ajax:
                return JsonResponse({'success': True, 'message': success_text})
            messages.success(request, success_text)
            return redirect('/#contact')
        else:
            if is_ajax:
                errors = {field: [str(err) for err in errs] for field, errs in form.errors.items()}
                return JsonResponse(
                    {
                        'success': False,
                        'message': 'Please check the highlighted fields and try again.',
                        'errors': errors,
                    },
                    status=400,
                )
            messages.error(request, 'Please check the form fields below and try again.')
    else:
        form = ContactForm()

    context = {
        'profile': profile,
        'hobbies': hobbies,
        'design_skills': design_skills,
        'dev_skills': dev_skills,
        'projects': projects,
        'form': form,
    }
    return render(request, 'home.html', context)
