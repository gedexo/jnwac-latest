from django.urls import path

from . import views

app_name = "web"


urlpatterns = [
    path("", views.index, name="index"),
    # about
    path("about/", views.about, name="about"),
    path("about/foundation/", views.foundation, name="foundation"),
    path("about/vision-and-mission/", views.vision_mission, name="vision_mission"),
    path("about/educational-goals/", views.educational_goals, name="educational_goals"),
    path("about/education-policy/", views.education_policy, name="education_policy"),
    path("about/principal/", views.principal, name="principal"),
    path("about/chairman/", views.chairman, name="chairman"),
    path("about/secretary/", views.secretary, name="secretary"),
    path("about/director/", views.director, name="director"),
    path("about/manging_trustee/", views.manging_trusty, name="manging_trusty"),
    path("about/code-of-conduct/", views.code_of_conduct, name="code_of_conduct"),
    path('about/organogram/',views.organogram,name='organogram'),
    path("about/management/", views.management, name="management"),
    path("about/rti/", views.rti, name="rti"),
    # student-zone
    path("student-zone/club-and-form/", views.club_forum, name="club_forum"),
    path("student-zone/student-union/", views.student_union, name="student_union"),
    path("student-zone/PTA/", views.pta, name="pta"),
    path("student-zone/scholarships/", views.scholarships, name="scholarships"),
    path("student-zone/support-and-counseling/",views.support_counseling,name="support_counseling",),
    path("student-zone/achievements-and-awards/", views.achievements, name="achievements"),
    path('student-zone/Extension-Activities/',views.extensionactivity,name='extensionactivity'),
    path("student-zone/Extension-Activities/<slug:slug>/", views.extensionactivity_detail, name="extensionactivity_detail"),
    path('student-zone/Best-Practices/',views.bestpractice,name='bestpractice'),
    path("student-zone/Best-Practices/<slug:slug>/", views.bestpractice_detail, name="bestpractice_detail"),
    path("student-zone/cell-commitee/",views.cell_commitee,name="cell-commitee"),
    path("student-zone/cell-commitee/<slug:slug>/",views.cell_committee_detail,name="cell-commitee-detail"),
    path("student-zone/grievance-redressal-form/",views.grievance_redressal_form,name="grievance_redressal_form"),
    path("student-zone/forms-to-download/", views.forms_to_download, name="forms_to_download"),
    
    # academics
    path("academics/programmes/", views.ProgrammesView.as_view(), name="courses"),
    path('academics/programmes/PLOs/',views.plos_file,name='plos_file'),
    path('academics/programmes/policydocument/',views.policydocument_file,name='policydocument_file'),
    path("academics/faculty/", views.FacultyView.as_view(), name="faculty"),
    path('academics/Non-Teaching-Staff/',views.NonTeachingStaff.as_view(),name="Non-Teaching-Staff"),
    path('academics/Internal-Examination-Cell/',views.internal_examination,name='internal_examination'),
    path('academics/add-on-certificate-course/',views.addoncourse,name='addoncourse'),
    path("academics/facilities/", views.FacilityView.as_view(), name="facilities"),
    path('academics/annual-report/', views.acadamicannualreport, name='acadamicannualreport'),
    # iqac
    path("IQAC/composition/", views.iqac_composition, name="iqac_composition"),
    path("IQAC/objective/", views.iqac_objective, name="iqac_objective"),
    path("IQAC/Vision-and-Mission/", views.iqac_vision, name="iqac_vision"),
    path("IQAC/functions/", views.iqac_functions, name="iqac_functions"),
    path("IQAC/Anual-Report/", views.iqac_anual_report, name="iqac_anual_report"),
    path("IQAC/Minutes/", views.iqac_minutes, name="iqac_minutes"),
    path("IQAC/Feedback-Forms/", views.iqac_feedback_forms, name="iqac_feedback_forms"),
    path("IQAC/SSR-Documents/", views.iqac_ssr, name="iqac_ssr"),
    path('IQAC/feedbacks/', views.feedback, name='feedback'),

    # path('IQAC/NAAC-Documents/',views.naacdocument,name='naacdocument'),
    # path('naac/<slug:slug>/', views.naacdocument_detail, name='naacdocument_detail'),
    # path('naac/<slug:naacdocument_slug>/<slug:slug>/', views.naacdocumentname_detail, name='naacdocumentname_detail'),
    # other
    path("research/", views.research, name="research"),
    path("mou/", views.mou, name="mou"),
    path("publication/", views.publication, name="publication"),
    path("contact/", views.contact, name="contact"),
    path("gallery/facilities/", views.gallery_facilities, name="gallery_facilities"),
    path("gallery/achievements/", views.gallery_achievement, name="gallery_achievement"),
    path("gallery/mou/", views.gallery_mou, name="gallery_mou"),
    path("gallery/campus/", views.gallery_campus, name="gallery_campus"),
    path("event/details/<str:pk>/", views.event_details, name="event_detail"),
    
    
    #naac
    path('alumni/',views.alumni,name='alumni'),
    path('notification/',views.notification,name='notification'),
    path('news/',views.news,name='news'),
    path('naac/<slug:slug>/', views.naacdocument_detail, name='naacdocument_detail'),
    path('naac/<slug:naacdocument_slug>/<slug:slug>/', views.naacdocumentname_detail, name='naacdocumentname_detail'),
]
