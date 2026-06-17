from django.shortcuts import render, get_object_or_404
from .models import Student

# 生徒情報を全て取得するビュー関数
def get_all_student(request):
    # ★ SELECT * FROM Student; と同じ
    # Studentテーブルの全ての生徒データを取得し、student_listに格納
    student_list = Student.objects.all()
    
    # 'educationapp/student_list.html' テンプレートを表示する
    # {'students': student_list} でテンプレートにデータを渡している
    return render(request, 
                'educationapp/student_list.html', {'students': student_list})

# 生徒情報をIDで取得するビュー関数
def get_student_by_id(request, id):
    # ★ SELECT * FROM Student WHERE id = 値; と同じ
    # 名前が一致する生徒を取得、該当する生徒がいない場合は404エラーを表示
    student = get_object_or_404(Student, id = id)
    
    # 'educationapp/student_detail.html' テンプレートを表示し、取得した生徒データを渡す
    return render(request, 
                'educationapp/student_detail.html', {'student': student})
