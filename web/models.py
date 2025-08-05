import datetime
from ckeditor.fields import RichTextField
from django.db import models
from django.urls import reverse, reverse_lazy
from tinymce.models import HTMLField


class Site(models.Model):
    name = models.CharField(max_length=200)
    number = models.CharField("Contact Number", max_length=15)
    email = models.EmailField()
    address = models.CharField(max_length=200)
    facebook_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    location = models.URLField(blank=True, null=True)
    small_about = models.TextField(blank=True, null=True)
    about_content = RichTextField(blank=True, null=True, config_name="extends")

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(unique=True)
    syllabus = models.FileField(blank=True, null=True)

    class Meta:
        verbose_name = "Course"
        verbose_name_plural = "Courses"

    def __str__(self):
        return self.name
    

class CodeOfConduct(models.Model):
    name = models.CharField(max_length=200)
    file = models.FileField(blank=True,null=True)

    class Meta:
        verbose_name = ('Code of Conduct')
        verbose_name_plural = ('Code of Conducts')

    def __str__(self):
        return self.name
    

class Organogram(models.Model):
    name = models.CharField(max_length=200)
    file = models.FileField(blank=True,null=True)
    
    class Meta:
        verbose_name = ('Organogram')
        verbose_name_plural = ('Organogram')

    def __str__(self):
        return self.name


class AcademicYear(models.Model):
    name = models.CharField(max_length=10)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name
    

class PLOsFile(models.Model):
    name = models.CharField(max_length=120)
    file = models.FileField(upload_to='academics/programmes/PLOs/')
    date = models.DateField(blank=True,null=True)

    class Meta:
        verbose_name = ("Programme PLOs")
        verbose_name_plural = ("Programme PLOs")
        ordering = ("-id",)

    def __str__(self):
        return str(self.name)   


class PolicyDocumentFile(models.Model):
    name = models.CharField(max_length=120)
    file = models.FileField(upload_to='academics/programmes/PolicyDocumentFile/')
    date = models.DateField(blank=True,null=True)

    class Meta:
        verbose_name = ("Policy Document")
        verbose_name_plural = ("Policy Documents")
        ordering = ("-id",)

    def __str__(self):
        return self.name



class Faculty(models.Model):
    FACULTY_TYPE_CHOICES = [
        ("TEACHING", 'Teaching'),
        ("NON_TEACHING", 'Non-Teaching'),

    ]
    name = models.CharField(max_length=200)
    faculty_type = models.CharField(max_length=20, choices=FACULTY_TYPE_CHOICES, default="TEACHING")
    qualification = models.CharField(max_length=200,blank=True,null=True)
    image = models.ImageField(blank=True,null=True,help_text='recommeted size :820*700')
    designation = models.CharField(max_length=200)
    resume = models.FileField(upload_to="faculty/resume", blank=True, null=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = ('Faculties')
        verbose_name_plural = ('Faculties')
        ordering = ('id',)


class InternalExaminationPolicyDocument(models.Model):
    name = models.CharField(max_length=200)
    file = models.FileField(blank=True, null=True, upload_to='policy_documents', help_text="Add internal examination policy document")

    class Meta:
        verbose_name = ('Internal Examination Cell')
        verbose_name_plural = ('Internal Examination Cells')

    def __str__(self):  
        return self.name


class InternalExaminationCommittee(models.Model):
    cell = models.ForeignKey(InternalExaminationPolicyDocument,on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)
    image = models.ImageField(blank=True,null=True)

    class Meta:
        verbose_name = ('Internal Examination Committee')
        verbose_name_plural = ('Internal Examination Committees')

    def __str__(self):
        return self.name


class InternalExaminationGuideline(models.Model):
    cell = models.ForeignKey(InternalExaminationPolicyDocument,on_delete=models.CASCADE)
    guideline = models.CharField(max_length=200)

    class Meta:
        verbose_name = ('Internal Examination Guideline')
        verbose_name_plural = ('Internal Examination Guidelines')

    def __str__(self):
        return self.guideline


class GrievanceRedressalForm(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()

    class Meta:
        verbose_name = ('Grievance Redressal Form')
        verbose_name_plural = ('Grievance Redressal Forms')


    def __str__(self):
        return self.name

class ReExamination(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()

    class Meta:
        verbose_name = ('Re-Examination')
        verbose_name_plural = ('Re-Examinations')


    def __str__(self):
        return self.name


class AddOnCertificateCourse(models.Model):
    name = models.CharField(max_length=200)
    file = models.FileField(blank=True,null=True)

    class Meta:
        verbose_name = ('Add On Certificate Course')
        verbose_name_plural = ('Add On Certificate Courses')

    def __str__(self):
        return self.name


class Publication(models.Model):
    name = models.CharField(max_length=200)
    type = models.CharField(
        max_length=200,
        choices=(
            ("mishkaath-printed-magazine", "Mishkaath Printed magazine"),
            ("arabic-magazines", "Arabic Magazines"),
            ("teacher-publications", "Teachers' Publications"),
            ("student-publications", "Students' Publications"),
            ("research-publications", "Researchs' Publications"),
            ("manuscripts", "Manuscripts"),
            ("other", "Other"),
        ),
    )
    cover_photo = models.ImageField()
    file = models.FileField(blank=True, null=True)

    def __str__(self):
        return self.name


class Contact(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()

    def __str__(self):
        return self.name


class Club(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(blank=True, null=True)
    is_club = models.BooleanField(default=False)
    is_forum = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Union(models.Model):
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    def get_members(self):
        return UnionMember.objects.filter(union=self)


class UnionMember(models.Model):
    union = models.ForeignKey(Union, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)
    image = models.ImageField(blank=True, null=True)

    def __str__(self):
        return self.name


class TrustBoard(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

    def get_members(self):
        return Management.objects.filter(trust_board=self)


class Management(models.Model):
    order = models.IntegerField(
        blank=True,
        null=True,
    )
    trust_board = models.ForeignKey(TrustBoard, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)
    image = models.ImageField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ("order",)


class Event(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    place = models.CharField(max_length=200)
    cover_image = models.ImageField(
        blank=True, null=True, help_text="recommened size : 600*400"
    )
    date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_event = models.BooleanField(default=True)
    is_update = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Event"
        verbose_name_plural = "Events"
        ordering = ("-date",)

    def get_images(self):
        return EventImage.objects.filter(event=self)

    def get_absolute_url(self):
        return reverse("web:event_detail", kwargs={"pk": self.pk})

    def get_other_events(self):
        return Event.objects.filter(is_active=True, is_event=True).exclude(pk=self.pk)

    def get_other_updates(self):
        return Event.objects.filter(is_active=True, is_update=True).exclude(pk=self.pk)


class EventImage(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="event_images/")


class Research(models.Model):
    content = RichTextField(config_name="extends")

    def __str__(self):
        return f"{self.id}"

    def get_images(self):
        return ResearchImage.objects.filter(research=self)


class ResearchImage(models.Model):
    research = models.ForeignKey(Research, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="research_images/")


class AchievemetAndAward(models.Model):
    order = models.IntegerField(blank=True, null=True, unique=True)
    image = models.ImageField(upload_to="achievements_awards/")

    class Meta:
        ordering = ("order", "id")
        verbose_name = "Achievemet & Award"
        verbose_name_plural = "Achievemets & Awards"

    def __str__(self):
        return f"{self.id}"

    
class Campus(models.Model):
    order = models.IntegerField(blank=True, null=True, unique=True)
    image = models.ImageField(upload_to="campus_images/")
    
    class Meta:
        ordering = ("order", "id")
        verbose_name = "Campus Image"
        verbose_name_plural = "Campus Images"

    def __str__(self):
        return f"{self.id}"
    

class ExtensionActivity(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True,blank=True, null=True)
    image = models.ImageField(blank=True,null=True,upload_to='extension_activities')
    name = models.CharField(max_length=50)
    description  = HTMLField(blank=True,null=True)

    def get_absolute_url(self):
        return reverse_lazy("web:extensionactivity_detail", kwargs={"slug": self.slug})

    class Meta:
        verbose_name = ('Extension Activity')
        verbose_name_plural = ('Extension Activities')

    def __str__(self):
        return self.title    


class BestPractices(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True,blank=True, null=True)
    image = models.ImageField(blank=True,null=True,upload_to='extension_activities')
    description  = HTMLField(blank=True,null=True)

    def get_absolute_url(self):
        return reverse_lazy("web:bestpractice_detail", kwargs={"slug": self.slug})

    class Meta:
        verbose_name = ('Best Practice')
        verbose_name_plural = ('Best Practices')

    def __str__(self):
        return self.title


class CellCommittee(models.Model):
    title = models.CharField(max_length=180)
    description = models.TextField()
    image = models.ImageField(upload_to="Cell-Commitee/")
    grievance_form = models.URLField(blank=True,null=True)
    slug = models.SlugField(blank=True,null=True)
    
    def get_absolute_url(self):
        return reverse("web:cell-commitee-detail", kwargs={"slug": self.slug})
    
    class Meta:
        verbose_name = ('Cell/Committees')
        verbose_name_plural = ('Cell/Committees')
    
    def __str__(self):
        return self.title
    
    
class CellCommitteeSubHeading(models.Model):
    cell_committee = models.ForeignKey(CellCommittee, on_delete=models.CASCADE)
    title = models.CharField(max_length=180, blank=True, null=True)
    pdf = models.FileField(upload_to="Cell-Committee-Pdf/", blank=True, null=True)
    
    class Meta:
        verbose_name = ('Cell/Committee Sub Heading')
        verbose_name_plural = ('Cell/Committee Sub Heading')
    
    def __str__(self):
        return self.title


class PTA(models.Model):
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    content = RichTextField(blank=True, null=True, config_name="extends")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "PTA"
        verbose_name_plural = "PTA"

    def get_members(self):
        return PTAMember.objects.filter(pta=self)


class PTAMember(models.Model):
    PTA_DESI = (
        ("President ", "President "),
        ("Vice-President ", "Vice-President "),
        ("Secretary", "Secretary"),
        ("Joint Secretary", "Joint Secretary"),
        ("Treasurer", "Treasurer"),
        ("Executive Members", "Executive Members"),
    )
    pta = models.ForeignKey(PTA, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    designation = models.CharField(max_length=50, choices=PTA_DESI)
    image = models.ImageField(blank=True, null=True)
    order = models.IntegerField(
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "PTA Member"
        verbose_name_plural = "PTA Members"
        ordering = ("order",)
        unique_together = ("pta", "name", "designation", "order")


class Scholarship(models.Model):
    name = models.CharField(max_length=200)
    content = RichTextField(blank=True, null=True, config_name="extends")

    def __str__(self):
        return self.name

    def get_report(self):
        return ScholarshipReport.objects.filter(scholarship=self)


class ScholarshipReport(models.Model):
    scholarship = models.ForeignKey(Scholarship, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    file = models.FileField()


class SupportAndCounseling(models.Model):
    name = models.CharField(max_length=200)
    content = RichTextField(blank=True, null=True, config_name="extends")

    def __str__(self):
        return self.name


class Facility(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField()
    content = RichTextField(blank=True, null=True, config_name="extends")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Facility"
        verbose_name_plural = "Facilities"


class Iqac(models.Model):
    content = RichTextField()
    objective = RichTextField(blank=True, null=True, config_name="extends")
    vision = RichTextField(blank=True, null=True, config_name="extends")
    mission = RichTextField(blank=True, null=True, config_name="extends")
    functions = RichTextField(blank=True, null=True, config_name="extends")

    def __str__(self):
        return f"{self.content}"

    class Meta:
        verbose_name = "IQAC"
        verbose_name_plural = "IQAC"

    def get_members(self):
        return CompositionMember.objects.filter(iqac=self)

    def get_feedback(self):
        return FeedbackForm.objects.filter(iqac=self)

    def get_ssr(self):
        return SSRDocument.objects.filter(iqac=self)

    def get_minute(self):
        return Minute.objects.filter(iqac=self)

    def get_annual_report(self):
        return AnnualReport.objects.filter(iqac=self)


class Visionandmission(models.Model):
    title = models.CharField(max_length=180)
    description = models.TextField()

    is_mission = models.BooleanField(default=False)
    is_vission = models.BooleanField(default=False)
     
    class Meta:
        verbose_name = ('Vision/Mission')
        verbose_name_plural = ('Visions/Missions')
    
    def __str__(self):
        return self.title
    

class VMcorevalues(models.Model):
    point = models.TextField()
     
    class Meta:
        verbose_name = ('Core Value')
        verbose_name_plural = ('Core Values')
    
    def __str__(self):
        return self.point
    

class Notification(models.Model):
    title = models.CharField(max_length=180)
    image = models.ImageField(upload_to="Notification/")
    description = models.TextField()
    slug = models.SlugField(blank=True,null=True)
    class Meta:
        verbose_name = ('Notification')
        verbose_name_plural = ('Notifications')
    
    def __str__(self):
        return self.title 


class News(models.Model):
    title = models.CharField(max_length=180)
    image = models.ImageField(upload_to="Notification/")
    content = models.TextField()
    slug = models.SlugField(blank=True,null=True)
    class Meta:
        verbose_name = ('News')
        verbose_name_plural = ('Newses')
    
    def __str__(self):
        return self.title 



class CompositionMember(models.Model):
    iqac = models.ForeignKey(Iqac, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)


class FeedbackForm(models.Model):
    iqac = models.ForeignKey(Iqac, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    file = models.FileField()


class SSRDocument(models.Model):
    iqac = models.ForeignKey(Iqac, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    file = models.FileField()


class Minute(models.Model):
    iqac = models.ForeignKey(Iqac, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    file = models.FileField()


class AnnualReport(models.Model):
    iqac = models.ForeignKey(Iqac, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    file = models.FileField()


class MOU(models.Model):
    name = models.CharField(max_length=200)
    mou_file = models.FileField(blank=True, null=True)
    activity_report = models.FileField(blank=True, null=True)
    collaboration = models.FileField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "MOU"
        verbose_name_plural = "MOUs"


class MOUImage(models.Model):
    image = models.ImageField(upload_to="mou_images/")

    class Meta:
        verbose_name = "MOU Image"
        verbose_name_plural = "MOU Images"

    def __str__(self):
        return f"{self.id}"


class HomeBanner(models.Model):
    image = models.ImageField()
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "HomeBanner"
        verbose_name_plural = "HomeBanners"

    def __str__(self):
        return f"{self.id}"


class Rti(models.Model):
    name = models.CharField(max_length=200)
    rti_file = models.FileField(blank=True, null=True)

    class Meta:
        verbose_name = "RTI Declaration"
        verbose_name_plural = "RTI Declarations"

    def __str__(self):
        return self.name




class NAACDocument(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, max_length=100, blank=True ,null=True, help_text="Check the page URL: https://www.jntcedavanna.com/iqac/naac/enter-the-slug/")
    is_deleted = models.BooleanField(default=False)

    class Meta:
        verbose_name = ("NAAC Document")
        verbose_name_plural = ("NAAC Documents")
        ordering = ("id",)
        
    # def get_absolute_url(self):
    #     return reverse_lazy("iqac:naac", kwargs={"slug": self.slug})
    def get_absolute_url(self):
        return reverse('iqac:naacdocument_detail', args=[self.slug])

    def __str__(self):
        return self.name


class NAACDocumentName(models.Model):
    naac_document = models.ForeignKey(NAACDocument, related_name='subcategories', on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, max_length=100, blank=True ,null=True)
    is_deleted = models.BooleanField(default=False)
    link = models.URLField( max_length=200,blank=True,null=True,)

    class Meta:
        verbose_name = ("NAAC Document Name")
        verbose_name_plural = ("NAAC Documents Name")
        ordering = ("id",)
        
    # def get_absolute_url(self):
    #     return reverse_lazy("iqac:naac", kwargs={"slug": self.slug})

    def get_absolute_url(self):
        return reverse('web:naacdocumentname_detail', args=[self.naac_document.slug, self.slug])

    def save(self, *args, **kwargs):
        if not self.link:
            self.link = f"https://www.jnwac.org/naac/{self.naac_document.slug}/{self.slug}/"
        super(NAACDocumentName, self).save(*args, **kwargs)
    

    def __str__(self):
        return self.name


class NaacDocumentFile(models.Model):
    title = models.CharField(max_length=100,null=True,blank=True)
    naac_document_name = models.ForeignKey(NAACDocumentName, related_name='files', on_delete=models.CASCADE,blank=True ,null=True)
    file = models.FileField(upload_to="iqac/RTL/files/")
    
    
    class Meta:
        verbose_name = ("NAAC Document File")
        verbose_name_plural = ("NAAC Document Files")
        ordering = ("id",)
    
    def get_absolute_url(self):
        return reverse('web:naacdocumentfile_detail', args=[self.naac_document_name.naac_document.slug, self.naac_document_name.slug, self.id])
    
    
    def __str__(self):
        return f'{self.naac_document_name}'
    

class Feedback(models.Model):
    academic_year = models.ForeignKey(AcademicYear,on_delete=models.CASCADE)
    feedback_title = models.CharField(max_length=100,null=True,blank=True)
    file = models.FileField(upload_to="iqac/feedback/files/")


    class Meta:
        verbose_name = ('Feedback')
        verbose_name_plural = ('Feedbacks')

    def __str__(self):
        return self.feedback_title
    

class AlumniMember(models.Model):
    name = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)
    image = models.ImageField(blank=True,null=True)

    class Meta:
        verbose_name = ('Alumni Member')
        verbose_name_plural = ('Alumni Members')

    def __str__(self):
        return self.name    
    

class Alumni(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(blank=True,null=True)

    class Meta:
        verbose_name = ('Alumni')
        verbose_name_plural = ('Alumnies')

    def __str__(self):
        return self.title
    


class AcadamicAnnualReport(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="acadamic/annual-report/files/")

    class Meta:
        verbose_name = ('Acadamic Annual Report')
        verbose_name_plural = ('Acadamic Annual Reports')

    def __str__(self):
        return self.title


    
class Announcement(models.Model):
    title = models.CharField(max_length=255)
    link = models.URLField(max_length=200, null=True, blank=True)
    date = models.DateField(default=datetime.date.today)

    class Meta:
        verbose_name = ("Announcement")
        verbose_name_plural = ("Announcements")
        ordering = ("-id",)

    def __str__(self):
        return self.title

    

class FormToDownload(models.Model):
    name = models.CharField(max_length=225)
    pdf = models.FileField(upload_to="forms_to_download")

    class Meta:
        verbose_name = ("Form To Download")
        verbose_name_plural = ("Forms To Download")

    def __str__(self):
        return self.name