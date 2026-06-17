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

# 生徒情報をフィルタするビュー関数
def filter_students(request):
    # 初期クエリセット: 全生徒
    students = Student.objects.all()

    # GETパラメータからフィルタ条件（名前）を取得
    name_query = request.GET.get('name')

    # ★ SELECT * FROM Student WHERE name LIKE '%name_query%'; と同じ
    # 名前の部分一致フィルタ
    if name_query:
        students = students.filter(name__icontains=name_query)

    # GETパラメータからフィルタ条件（年齢）を取得
    age_query = request.GET.get('age')
    age_operator = request.GET.get('age_operator')

    # 年齢の条件フィルタ
    if age_query and age_operator:
        try:
            age_value = int(age_query)
            if age_operator == 'lt':  # より小さい
                # ★ SELECT * FROM Student WHERE age < age_value; と同じ
                students = students.filter(age__lt=age_value)
            elif age_operator == 'eq':  # 同値
                # ★ SELECT * FROM Student WHERE age = age_value; と同じ
                students = students.filter(age=age_value)
            elif age_operator == 'gt':  # より大きい
                # ★ SELECT * FROM Student WHERE age > age_value; と同じ
                students = students.filter(age__gt=age_value)
        except ValueError:
            # 年齢が整数でない場合はフィルタをスキップ
            pass
        
    return render(request, 
                'educationapp/student_list.html', {'students': students})

# 生徒とプロフィールを結合するビュー関数
def student_with_profile_list(request):
    # StudentとProfileを内部結合し、全てのデータを取得
    students_with_profiles = Student.objects.select_related('profile')

    # テンプレートにデータを渡して表示
    return render(request, 'educationapp/student_with_profile_list.html', 
                {'students_with_profiles': students_with_profiles})
