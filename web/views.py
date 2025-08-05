from django.http import JsonResponse
from django.shortcuts import render,get_object_or_404
from django.views.generic import ListView

from web.forms import ContactForm ,GrievanceRedressalForm,ReExaminationForm
from web.models import (
    MOU,
    PTA,
    AchievemetAndAward,
    Campus,
    Club,
    Course,
    Event,
    Facility,
    Faculty,
    HomeBanner,
    Iqac,
    MOUImage,
    Publication,
    Research,
    Scholarship,
    SupportAndCounseling,
    TrustBoard,
    Union,
    Rti,
    CodeOfConduct,
    Organogram,
    PLOsFile,
    PolicyDocumentFile,
    InternalExaminationCommittee,
    InternalExaminationGuideline,
    InternalExaminationPolicyDocument,
    AddOnCertificateCourse,
    ExtensionActivity,
    BestPractices,
    CellCommittee,
    CellCommitteeSubHeading,
    Feedback,
    AlumniMember,
    Alumni,
    Visionandmission,
    Notification,
    VMcorevalues,
    News,
    AcademicYear,
    NAACDocument,
    NaacDocumentFile,
    NAACDocumentName,
    AcadamicAnnualReport,
    Announcement,
    FormToDownload
)


def index(request):
    achievements = AchievemetAndAward.objects.all().order_by("order")
    events = Event.objects.filter(is_active=True)
    updates = events.filter(is_update=True)[:6]
    activities = events.filter(is_event=True)[:6]
    announcements = Announcement.objects.all()
    context = {
        "title": "Home",
        "is_home": True,
        "banners": HomeBanner.objects.all(),
        "achievements": achievements,
        "activities": activities,
        "updates": updates,
        "announcements": announcements
    }
    return render(request, "web/index.html", context)


def research(request):
    instance = Research.objects.last()
    context = {
        "title": "Research",
        "is_research": True,
        "instance": instance,
    }
    return render(request, "web/research.html", context)


def mou(request):
    instances = MOU.objects.all()
    context = {
        "title": "MoUs And Collaborations",
        "is_mou": True,
        "instances": instances,
        "images": MOUImage.objects.all(),
    }
    return render(request, "web/mou.html", context)


def publication(request):
    instances = Publication.objects.all()
    category = request.GET.get("category")
    if publication:
        instances = instances.filter(type=category)

    context = {
        "title": "publications : " + category if category else "Publications",
        "is_publication": True,
        "category": category,
        "instances": instances,
    }
    return render(request, "web/publication.html", context)


def about(request):
    context = {
        "title": "About",
        "is_about": True,
        "is_about_jne": True,
    }
    return render(request, "web/about.html", context)


def gallery_facilities(request):
    instances = Facility.objects.all()
    context = {
        "title": "Gallery",
        "is_facility": True,
        "instances": instances,
    }
    return render(request, "web/gallery.html", context)


def news(request):
    news = News.objects.all()
    context = {
        "title": "News",
        "is_news": True,
        "news": news,
    }
    return render(request, "web/news.html", context)


def gallery_achievement(request):
    instances = AchievemetAndAward.objects.all()
    context = {
        "title": "Gallery",
        "is_achievement": True,
        "instances": instances,
    }
    return render(request, "web/gallery.html", context)


def gallery_campus(request):
    instances = Campus.objects.all()
    context = {
        "title": "Gallery",
        "is_campus": True,
        "instances": instances,
    }
    return render(request, "web/gallery.html", context)
def gallery_mou(request):
    instances = MOUImage.objects.all()
    context = {
        "title": "Gallery",
        "is_mou": True,
        "instances": instances,
    }
    return render(request, "web/gallery.html", context)


def event_details(request, pk):
    instance = Event.objects.get(pk=pk)
    is_update = False
    if instance.is_update:
        is_update = True

    context = {
        "title": "Event Details",
        "is_update": is_update,
        "instance": instance,
    }
    return render(request, "web/event_details.html", context)


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            response_data = {
                "status": "true",
                "title": "Successfully Submitted",
                "message": "Message successfully submitted. Thank you!",
            }
        else:
            print(form.errors)
            response_data = {
                "status": "false",
                "title": "Form validation error",
            }
        return JsonResponse(response_data)
    else:
        context = {
            "is_contact": True,
            "form": form,
            "title": "Contact Us",
        }
    return render(request, "web/contact.html", context)


def foundation(request):
    context = {
        "title": "foundation",
        "is_about": True,
        "is_foundation": True,
    }
    return render(request, "web/foundation.html", context)


def vision_mission(request):
    mission = Visionandmission.objects.filter(is_mission=True).last()
    vission = Visionandmission.objects.filter(is_vission=True).last()
    values = VMcorevalues.objects.all()
    context = {
        "title": "Vision and Mission",
        "is_about": True,
        "is_vision_mission": True,
        "mission": mission,  
        "vission": vission,
        "values":values  
    }
    return render(request, "web/vision_mission.html", context)



def educational_goals(request):
    context = {
        "title": "Educational Goals",
        "is_about": True,
        "is_educational_goals": True,
    }
    return render(request, "web/educational_goals.html", context)


def education_policy(request):
    context = {
        "title": "Education Policy ",
        "is_about": True,
        "is_education_policy": True,
    }
    return render(request, "web/education_policy.html", context)


def principal(request):
    context = {
        "title": "Principal's Message",
        "is_about": True,
        "is_principal": True,
    }
    return render(request, "web/principal.html", context)


def chairman(request):
    context = {
        "title": "Chairman's Message",
        "is_about": True,
        "is_chairman": True,
    }
    return render(request, "web/chairman.html", context)


def secretary(request):
    context = {
        "title": "Secretary's Message",
        "is_about": True,
        "is_secretary": True,
    }
    return render(request, "web/secretary.html", context)


def director(request):
    context = {
        "title": "Director's Message",
        "is_about": True,
        "is_director": True,
    }
    return render(request, "web/director.html", context)


def manging_trusty(request):
    context = {
        "title": "The Message of Managing Trustee",
        "is_about": True,
        "is_manging_trusty": True,
    }
    return render(request, "web/manging_trusty.html", context)


def code_of_conduct(request):
    instances = CodeOfConduct.objects.last()
    context = {
        
       'title': 'Code Of Conduct',
       'is_code_of_conduct': True,
       'instances':instances,
    }
    return render(request, 'web/code_of_conduct.html', context)


def organogram(request):
    instances = Organogram.objects.last()
    context = {
        
       'title': 'Organogram',
       'is_organogram': True,
       'instances':instances,
    }
    return render(request, 'web/organogram.html', context)


def management(request):
    instance = TrustBoard.objects.last()
    context = {
        "title": "Management",
        "is_about": True,
        "is_management": True,
        "instance": instance,
    }
    return render(request, "web/management.html", context)


class ProgrammesView(ListView):
    model = Course
    template_name = "web/programmes.html"
    context_object_name = "courses"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Programmes"
        context["is_programmes"] = True
        context["is_academic"] = True
        return context


def plos_file(request):
    files = PLOsFile.objects.all()
    
    context = {
        "is_cell_committee":True,
        "files":files,
        'is_plos': True,
        "title" : "Programme PLOs"
    }
    return render(request,"web/plo.html",context)


def policydocument_file(request):
    files = PolicyDocumentFile.objects.all()
    
    context = {
        "is_cell_committee":True,
        "files":files,
        'is_clos': True,
        "title" : "Policy Documents"
    }
    return render(request,"web/policydocument.html",context)


class FacultyView(ListView):
    model = Faculty
    template_name = "web/faculty.html"
    context_object_name = "teachers"

    def get_queryset(self):
       return Faculty.objects.filter(faculty_type='TEACHING')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Faculty"
        context["is_faculty"] = True
        context["is_academic"] = True
        return context


class NonTeachingStaff(ListView):
    model = Faculty
    template_name = 'web/none_teaching_staff.html'
    context_object_name = 'teachers'
    
    def get_queryset(self):
       return Faculty.objects.filter(faculty_type='NON_TEACHING')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Non-Teaching Staffs '
        context['is_non_teaching_staff'] = True
        context['is_academic'] = True
        return context



def internal_examination(request):
    committee = InternalExaminationCommittee.objects.all()
    policy = InternalExaminationPolicyDocument.objects.all()
    guidelines = InternalExaminationGuideline.objects.all()
    
    # Instantiate both forms
    grievance_form = GrievanceRedressalForm(request.POST or None)
    reexamination_form = ReExaminationForm(request.POST or None)
    
    if request.method == "POST":
        form_type = request.GET.get('form_type')
        print('form_type==',form_type)
        if form_type == 'grievance':
            grievance_form.save()
            response_data = {
                "status": "true",
                "title": "Successfully Submitted",
                "message": "Message successfully submitted. Thank you!",
            }
        elif form_type == 'reexamination': 
            reexamination_form.save()
            response_data = {
                "status": "true",
                "title": "Successfully Submitted",
                "message": "Message successfully submitted. Thank you!",
            }
        else:
            print(grievance_form.errors)
            print(reexamination_form.errors)
            response_data = {
                "status": "false",
                "title": "Form validation error",
            }
        return JsonResponse(response_data)
    else:
        context = {
            'title': 'Internal Examination Cell',
            'is_internal_examination': True,
            'committee': committee,
            'policy': policy,
            'guidelines': guidelines,
            'grievance_form': grievance_form, 
            'reexamination_form': reexamination_form,  
        }
    return render(request, 'web/internal_examination.html', context)



def addoncourse(request):
    courses = AddOnCertificateCourse.objects.all()
    context = {
       'title': 'Add-On Certificate Cources',
       'is_addoncourse': True,
       'courses':courses
    }
    return render(request, 'web/addoncourse.html', context)


class FacilityView(ListView):
    model = Facility
    template_name = "web/facilities.html"
    context_object_name = "instances"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Facilities"
        context["is_facilities"] = True
        context["is_academic"] = True
        return context


def club_forum(request):
    instances = Club.objects.all()

    context = {
        "title": "Club & Forum",
        "is_student_zone": True,
        "is_club_forum": True,
        "clubs": instances.filter(is_club=True),
        "forums": instances.filter(is_forum=True),
    }
    return render(request, "web/club_forum.html", context)


def student_union(request):
    instances = Union.objects.last()

    context = {
        "title": "Student Union",
        "is_student_zone": True,
        "is_student_union": True,
        "union": instances,
    }
    return render(request, "web/student_union.html", context)


def pta(request):
    instance = PTA.objects.last()

    context = {
        "title": "PTA",
        "is_student_zone": True,
        "is_pta": True,
        "instance": instance,
    }
    return render(request, "web/pta.html", context)


def scholarships(request):
    instance = Scholarship.objects.last()

    context = {
        "title": "Scholarship",
        "is_student_zone": True,
        "is_scholarship": True,
        "instance": instance,
    }
    return render(request, "web/scholarship.html", context)


def support_counseling(request):
    instance = SupportAndCounseling.objects.last()

    context = {
        "title": "Student Support & Counseling",
        "is_student_zone": True,
        "is_support_counseling": True,
        "instance": instance,
    }
    return render(request, "web/support_counseling.html", context)


def achievements(request):
    instances = AchievemetAndAward.objects.all()

    context = {
        "title": "Achievements And Awards",
        "is_student_zone": True,
        "is_achievements": True,
        "instances": instances,
    }
    return render(request, "web/achievements.html", context)


def extensionactivity(request):
    instances = ExtensionActivity.objects.all()
    context = {
       'title': 'Extension Activities',
       'is_extensionactivity': True,
       'instances':instances
    }
    return render(request, 'web/extensionActivity.html', context)


def extensionactivity_detail(request, slug):
    activity = ExtensionActivity.objects.get(slug=slug)
    context = {
                'title': 'Extension Activities',
                "is_extensionactivity": True,
                'activity': activity
               
               }
    return render(request, "web/extensionactivity-detail.html", context)


def bestpractice(request):
    instances = BestPractices.objects.all()
    context = {
       'title': 'Best Practices',
       'is_bestpractice': True,
       'instances':instances
    }
    return render(request, 'web/bestpractice.html', context)


def bestpractice_detail(request, slug):
    instance = BestPractices.objects.get(slug=slug)
    context = {
                'title': 'Best Practices',
                "is_bestpractice": True,
                'instance': instance
               
               }
    return render(request, "web/bestpractice_detail.html", context)


def cell_commitee(request):
    cell_committees = CellCommittee.objects.all()
    
    context = {
        "is_cell_committee":True,
        "cell_committees":cell_committees,
        "title" : "CELL & COMMITTEES"
    }
    return render(request,"web/cell-commitee.html",context)


def cell_committee_detail(request, slug):
    cell_committee = get_object_or_404(CellCommittee, slug=slug)
    cell_committee_subheadings = CellCommitteeSubHeading.objects.filter(cell_committee=cell_committee)
    
    context = {
        "cell_committee": cell_committee,
        "cell_committee_subheadings": cell_committee_subheadings,
         "title" : "CELL & COMMITTEES"
    }
    return render(request, "web/cell-committee-detail.html", context)


def grievance_redressal_form(request):
    grievance_form = GrievanceRedressalForm(request.POST or None)
    
    if request.method == "POST":
        if grievance_form.is_valid():
            grievance_form.save()
            response_data = {
                "status": "true",
                "title": "Successfully Submitted",
                "message": "Message successfully submitted. Thank you!",
            }
        else:
            response_data = {
                "status": "false",
                "title": "Form Validation Error",
                "errors": grievance_form.errors.as_json(),
            }
        return JsonResponse(response_data)

    context = {
        'title': 'Grievance Redressal Form',
        'is_grievance_redressal_form': True,
        'grievance_form': grievance_form,
    }
    return render(request, 'web/grievance_redressal_form.html', context)


def forms_to_download(request):
    forms_to_download = FormToDownload.objects.all()
    
    context = {
        'title': 'Forms To Download',
        'is_form_to_download': True,
        'forms_to_download': forms_to_download,
    }
    return render(request, 'web/form_to_download.html', context)

    
def iqac_composition(request):
    instance = Iqac.objects.last()
    context = {
        "title": "Composition",
        "is_iqac": True,
        "is_iqac_composition": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


def iqac_objective(request):
    instance = Iqac.objects.last()
    context = {
        "title": "Objective",
        "is_iqac": True,
        "is_iqac_objective": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


def iqac_vision(request):
    instance = Iqac.objects.last()
    context = {
        "title": "Vision & Mission",
        "is_iqac": True,
        "is_iqac_vision": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


def iqac_functions(request):
    instance = Iqac.objects.last()
    context = {
        "title": "Function",
        "is_iqac": True,
        "is_iqac_functions": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


def iqac_anual_report(request):
    instance = Iqac.objects.last()
    context = {
        "title": "Annual Report",
        "is_iqac": True,
        "is_iqac_anual_report": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


def iqac_minutes(request):
    instance = Iqac.objects.last()
    context = {
        "title": "Minutes",
        "is_iqac": True,
        "is_iqac_minutes": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


def iqac_feedback_forms(request):
    instance = Iqac.objects.last()
    context = {
        "title": "Feedback Forms",
        "is_iqac": True,
        "is_iqac_feedback_forms": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


def iqac_ssr(request):
    instance = Iqac.objects.last()
    context = {
        "title": "SSR Documents",
        "is_iqac": True,
        "is_iqac_ssr": True,
        "instance": instance,
    }
    return render(request, "web/iqac.html", context)


# def naacdocument(request,):
#     naac_pages = NAACDocument.objects.all()
#     return render(request, 'web/iqac.html', {'naac_pages': naac_pages,'is_nacc': True,})


# def naacdocument_detail(request, slug):
#     naac_page = get_object_or_404(NAACDocument, slug=slug)
#     naac_names = naac_page.subcategories.all()
#     return render(request, 'web/NAACpages.html', {'naac_page': naac_page, 'naac_names': naac_names})

# def naacdocumentname_detail(request, naacdocument_slug, slug):
#     naac_page = get_object_or_404(NAACDocument, slug=naacdocument_slug)
#     naac_name = get_object_or_404(NAACDocumentName, slug=slug, naac_document=naac_page)
#     naac_files = naac_name.files.all()

#     return render(request, "web/NAACpage.html", {"naac_page": naac_page, "naac_files": naac_files, 'naac_name': naac_name})


def feedback(request):
    academic_year = AcademicYear.objects.all()
    feedbacks = Feedback.objects.filter(academic_year__in=academic_year)
    
    context = {
       'title': 'Feedbacks',
       'is_feedback': True,
        'feedbacks': feedbacks,
        'academic_year': academic_year,
      
    }
    return render(request, 'web/feedback.html', context)


def rti(request):
    instance = Rti.objects.last()
    context = {
        "title": "RTI Declaration",
        "is_rti": True,
        "instance": instance,
    }
    return render(request, "web/rti.html", context)



#naac
def render_iqac_page(request):
    naac_pages = NAACDocument.objects.all()

    context = {
        "title": "Jamia Nadawiyya | IQAC",
        "naac_pages": naac_pages,
    }
    return render(request, "iqac/iqac.html", context)

def naacdocument_detail(request, slug):
    naac_page = get_object_or_404(NAACDocument, slug=slug)
    naac_names = naac_page.subcategories.all()
    return render(request, 'web/NAACpages.html', {'naac_page': naac_page, 'naac_names': naac_names})

def naacdocumentname_detail(request, naacdocument_slug, slug):
    naac_page = get_object_or_404(NAACDocument, slug=naacdocument_slug)
    naac_name = get_object_or_404(NAACDocumentName, slug=slug, naac_document=naac_page)
    naac_files = naac_name.files.all()
    return render(request, "web/NAACpage.html", {"naac_page": naac_page, "naac_files": naac_files, 'naac_name': naac_name})


def alumni(request):

    instances = AlumniMember.objects.all()
    alumnies = Alumni.objects.all()
    
    context = {
        
       'title': 'Alumni',
       'is_alumni': True,
       'instances':instances,
       'alumnies':alumnies
    }
    return render(request, 'web/alumni.html', context)


def notification(request):

    notification = Notification.objects.all()
    
    context = {
        
       'title': 'Notifications',
       'is_notification': True,
       'notification':notification
    }
    return render(request, 'web/notification.html', context)


def acadamicannualreport(request):
    reports = AcadamicAnnualReport.objects.all()

    context = {
        'title': 'Annual Reports',
        "reports":reports,
        'is_annualreport': True,
    }
    return render(request, 'web/annual-report.html', context)