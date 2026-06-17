from django.urls import path
from . import views
from django.views.generic import TemplateView

# URLパターンのリストを定義
urlpatterns = [
    # ORMを学習するindex画面を表示するURLパターン
    # 例: /exe04/
    path('', TemplateView.as_view(template_name='educationapp/orm_index.html'),
        name='orm_index'),
    
    # 生徒の一覧表示ビューに対応するURLパターン
    # 例: /exe04/student_list/
    path('student_list/', views.get_all_student, name='student_list'), 

    # 生徒の詳細表示ビューに対応するURLパターン
    # 例: /exe04/student/<int:id>/
    path('student/<int:id>/', views.get_student_by_id, name='student_detail'),

    # 検索条件に一致した生徒の一覧表示ビューに対応するURLパターン
    # 例: /exe04/students/   
    path('students/', views.filter_students, name='students_where'),

    # 生徒とプロフィール「１対１」を結合し、一覧表示ビューに対応するURLパターン
    # 例: /exe04/students_with_profiles/ 
    path('students_with_profiles/', views.student_with_profile_list, 
        name='student_join_profile'),

    # クラスに所属している生徒「１対多」の一覧表示ビューに対応するURLパターン
    # 例: /exe04/class_students/     
    path('class_students/', views.class_students, name='students_by_class'),

    # 生徒が所持する資格「多対多」の一覧表示ビューに対応するURLパターン
    # 例: /exe04/students_with_courses/         
    path('students_with_courses/', views.students_with_courses, 
        name='student_join_table_courses'),
]
