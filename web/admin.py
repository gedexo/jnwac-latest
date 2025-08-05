from django.contrib import admin
from import_export.admin import ImportExportModelAdmin

from .models import (
    MOU,
    PTA,
    AcademicYear,
    AchievemetAndAward,
    AnnualReport,
    Club,
    CompositionMember,
    Contact,
    Course,
    Event,
    EventImage,
    Facility,
    Faculty,
    FeedbackForm,
    HomeBanner,
    Iqac,
    Management,
    Minute,
    MOUImage,
    PTAMember,
    Publication,
    Research,
    ResearchImage,
    Scholarship,
    ScholarshipReport,
    Site,
    SSRDocument,
    SupportAndCounseling,
    TrustBoard,
    Union,
    UnionMember,
    Rti,
    CodeOfConduct,
    Organogram,
    PLOsFile,
    PolicyDocumentFile,
    InternalExaminationCommittee,
    InternalExaminationGuideline,
    InternalExaminationPolicyDocument,
    GrievanceRedressalForm,
    ReExamination,
    AddOnCertificateCourse,
    ExtensionActivity,
    BestPractices,
    CellCommittee,
    CellCommitteeSubHeading,
    Feedback,
    AlumniMember,
    Alumni,
    VMcorevalues,
    Visionandmission,
    Notification,
    News,
    NAACDocument,
    NaacDocumentFile,
    NAACDocumentName,
    AcadamicAnnualReport,
    Announcement,
    FormToDownload,
    Campus
)


class UnionMemberInline(admin.TabularInline):
    model = UnionMember
    extra = 1


class ResearchImageInline(admin.TabularInline):
    model = ResearchImage
    extra = 1


class PTAMemberInline(admin.TabularInline):
    model = PTAMember
    extra = 1


class ScholarshipReportInline(admin.TabularInline):
    model = ScholarshipReport
    extra = 1


class EventImageInline(admin.TabularInline):
    model = EventImage
    extra = 1


@admin.register(Site)
class Site(ImportExportModelAdmin):
    list_display = ("name", "number", "number")


@admin.register(AcademicYear)
class AcademicYear(ImportExportModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Faculty)
class Faculty(ImportExportModelAdmin):
    list_display = ("name", "designation", "faculty_type")
    search_fields = ("name",)


@admin.register(Course)
class Course(ImportExportModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Publication)
class Publication(ImportExportModelAdmin):
    list_display = ("name", "cover_photo", "type")
    list_filter = ("type",)


@admin.register(Visionandmission)
class Visionandmission(ImportExportModelAdmin):
    list_display = ("title",)


@admin.register(VMcorevalues)
class VMcorevalues(ImportExportModelAdmin):
    list_display = ("point",)    


@admin.register(Club)
class Club(ImportExportModelAdmin):
    list_display = ("name",)


@admin.register(Union)
class Union(ImportExportModelAdmin):
    list_display = ("name", "academic_year")
    list_filter = ("academic_year",)
    inlines = [UnionMemberInline]


@admin.register(Event)
class Event(ImportExportModelAdmin):
    list_display = ("name", "description", "date")
    inlines = [EventImageInline]


@admin.register(Contact)
class Contact(ImportExportModelAdmin):
    list_display = ("name", "email", "phone")


@admin.register(Research)
class Research(ImportExportModelAdmin):
    list_display = ("content",)
    inlines = [ResearchImageInline]


@admin.register(AchievemetAndAward)
class AchievemetAndAward(ImportExportModelAdmin):
    list_display = ("order", "image")


@admin.register(Campus)
class Campus(ImportExportModelAdmin):
    list_display = ("order", "image")
@admin.register(PTA)
class PTA(ImportExportModelAdmin):
    list_display = ("name", "academic_year")
    inlines = [PTAMemberInline]


@admin.register(Scholarship)
class Scholarship(ImportExportModelAdmin):
    list_display = ("name",)
    inlines = [ScholarshipReportInline]


@admin.register(SupportAndCounseling)
class SupportAndCounseling(ImportExportModelAdmin):
    list_display = ("content",)


@admin.register(Facility)
class Facility(ImportExportModelAdmin):
    list_display = ("name", "image")


class CompositionMemberInline(admin.TabularInline):
    model = CompositionMember
    extra = 1


class FeedbackFormInline(admin.TabularInline):
    model = FeedbackForm
    extra = 1


class SSRDocumentInline(admin.TabularInline):
    model = SSRDocument
    extra = 1


class MinuteInline(admin.TabularInline):
    model = Minute
    extra = 1


class AnnualReportInline(admin.TabularInline):
    model = AnnualReport
    extra = 1


@admin.register(Iqac)
class Iqac(ImportExportModelAdmin):
    list_display = ("content",)
    inlines = [
        CompositionMemberInline,
        FeedbackFormInline,
        SSRDocumentInline,
        MinuteInline,
        AnnualReportInline,
    ]


@admin.register(MOU)
class MOU(ImportExportModelAdmin):
    list_display = ("name", "mou_file", "activity_report", "collaboration")


@admin.register(MOUImage)
class MOUImage(ImportExportModelAdmin):
    list_display = (
        "id",
        "image",
    )


@admin.register(HomeBanner)
class HomeBanner(ImportExportModelAdmin):
    list_display = (
        "id",
        "image",
    )


class ManagementInline(admin.TabularInline):
    model = Management
    extra = 1


@admin.register(TrustBoard)
class TrustBoard(ImportExportModelAdmin):
    list_display = ("name",)
    inlines = [
        ManagementInline,
    ]


@admin.register(Rti)
class Rti(ImportExportModelAdmin):
    list_display = ("name",)
    
    
class NaacDocumentFileInline(admin.TabularInline):
    model = NaacDocumentFile
    extra = 1

class NAACDocumentNameInline(admin.TabularInline):
    model = NAACDocumentName
    extra = 1

@admin.register(NAACDocument)
class NAACDocumentAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {'slug': ('name',)}
    inlines = [NAACDocumentNameInline]

@admin.register(NAACDocumentName)
class NAACDocumentNameAdmin(admin.ModelAdmin):
    list_display = ("name","link",)
    prepopulated_fields = {'slug': ('name',)}
    inlines = [NaacDocumentFileInline]


@admin.register(CodeOfConduct)
class CodeOfConductAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Organogram)
class Organogram(ImportExportModelAdmin):
    list_display = ('name',)  


@admin.register(PLOsFile)
class PLOsFileAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(PolicyDocumentFile)
class PolicyDocumentFileAdmin(admin.ModelAdmin):
    list_display = ("name",)  


class InternalExaminationCommitteeInline(admin.TabularInline):  
    model = InternalExaminationCommittee
    extra = 1


class InternalExaminationGuidelineInline(admin.TabularInline): 
    model = InternalExaminationGuideline
    extra = 1

@admin.register(InternalExaminationPolicyDocument)
class InternalExaminationPolicyDocumentAdmin(ImportExportModelAdmin):
    list_display = ('name',)
    inlines = [InternalExaminationCommitteeInline, InternalExaminationGuidelineInline]


@admin.register(GrievanceRedressalForm)
class GrievanceRedressalForm(ImportExportModelAdmin):
    list_display = ('name','email')


@admin.register(ReExamination)
class ReExamination(ImportExportModelAdmin):
    list_display = ('name',)  


@admin.register(AddOnCertificateCourse)
class AddOnCertificateCourse(ImportExportModelAdmin):
    list_display = ('name',)


@admin.register(ExtensionActivity)
class ExtensionActivity(ImportExportModelAdmin):
    list_display = ('title',)
    prepopulated_fields = {'slug':('title',)}    


@admin.register(BestPractices)
class BestPractices(ImportExportModelAdmin):
    list_display = ('title',)
    prepopulated_fields = {'slug':('title',)}


@admin.register(Notification)
class Notification(ImportExportModelAdmin):
    list_display = ('title',)
    prepopulated_fields = {'slug':('title',)}    

@admin.register(News)
class News(ImportExportModelAdmin):
    list_display = ('title',)
    prepopulated_fields = {'slug':('title',)}    


class CellCommitteeSubHeadingInline(admin.TabularInline):
    model = CellCommitteeSubHeading
    extra = 1

@admin.register(CellCommittee)
class CellCommitteeAdmin(admin.ModelAdmin):
    list_display = ("title",)
    prepopulated_fields = {'slug':('title',)}
    inlines = [CellCommitteeSubHeadingInline]


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("feedback_title",) 


@admin.register(AlumniMember)
class AlumniMember(ImportExportModelAdmin):
    list_display = ('name',)


@admin.register(Alumni)
class Alumni(ImportExportModelAdmin):
    list_display = ('title',)


@admin.register(AcadamicAnnualReport)
class AcadamicAnnualReport(ImportExportModelAdmin):
    list_display = ('title',)

@admin.register(Announcement)
class AnnouncementAdmin(ImportExportModelAdmin):
    list_display = ("title", "date", "link",)

@admin.register(FormToDownload)
class FormToDownloadAdmin(ImportExportModelAdmin):
    list_display = ("name", "pdf",)