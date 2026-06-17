from django.db import models

#================================================================
# クラス (SchoolClass) テーブル
#================================================================
class SchoolClass(models.Model):
    # クラスの名前
    name = models.CharField(max_length=100)
    # クラスの説明
    description = models.TextField()

#================================================================
# コース (Course) テーブル
#================================================================
class Course(models.Model):
    # コースの名前
    title = models.CharField(max_length=100)
    # コースの説明
    description = models.TextField()
    # コースの開始日
    start_date = models.DateField()
    # コースの終了日
    end_date = models.DateField()

#================================================================
# 生徒 (Student) テーブル
#================================================================
class Student(models.Model):
    # 生徒の名前
    name = models.CharField(max_length=100)
    # 生徒の年齢
    age = models.IntegerField()
    # 入学日
    enrollment_date = models.DateField()
    # 1対多の関係を表現するForeignKey
    class_assigned = models.ForeignKey(
        SchoolClass,                # 関連する Class モデル
        on_delete=models.CASCADE,   # クラスが削除された場合、関連する生徒も削除
        related_name="students",    # クラスから生徒を逆参照する際の名前
        default=1                   # デフォルトで SchoolClass ID 1 に設定
    )
    # 多対多の関係を表現するManyToManyField
    courses = models.ManyToManyField(
        Course, related_name="enrolled_students")

#================================================================
# プロフィール (Profile) テーブル
#================================================================
class Profile(models.Model):
    # 生徒と1対1の関係を持つ
    # OneToOneFieldを使用し、生徒とプロフィールが1対1の関係を持ちます
    # on_delete=models.CASCADE（生徒が削除された場合、そのプロフィールも削除されます）
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    # 住所
    address = models.CharField(max_length=255)
    # 電話番号
    phone_number = models.CharField(max_length=20)
    # その他の情報
    bio = models.TextField(null=True, blank=True)
