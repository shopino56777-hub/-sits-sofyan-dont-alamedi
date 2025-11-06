# app.py (كود البايثون)
from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)

# بيانات ثابتة (كلمات السر يتم تخزينها هنا)
CORRECT_PASSWORD = "12345"
ESCAPE_ATTEMPTS = 0

@app.route('/')
def index():
    """تقديم صفحة الإطلاق الأسطورية"""
    return render_template('locked_page.html', attempt_count=ESCAPE_ATTEMPTS)

@app.route('/check_password', methods=['POST'])
def check_password_backend():
    """التحقق من كلمة المرور عبر الباك-إند"""
    data = request.json
    password = data.get('password')
    confirm = data.get('confirm')
    
    global ESCAPE_ATTEMPTS
    
    if password == CORRECT_PASSWORD and password == confirm:
        # إذا كانت كلمة المرور صحيحة، نسمح للفرونت-إند ببدء عملية الخروج
        return jsonify({'success': True, 'message': '🔓 بروتوكول الكود صحيح! جاري التحليل...'}), 200
    else:
        # إذا كانت كلمة المرور خاطئة، نزيد محاولات الهروب على السيرفر
        ESCAPE_ATTEMPTS += 1
        return jsonify({'success': False, 'message': '❌ فشل في المصادقة. النظام مُغلق.'}), 200

@app.route('/safe_redirect')
def safe_redirect():
    """مسار إعادة التوجيه النهائي الآمن"""
    # يمكن هنا تسجيل الخروج الآمن أو تنظيف الجلسة
    return redirect("about:blank") # يمكن تغييرها إلى رابطك الفعلي

if __name__ == '__main.Zmain__':
    # تشغيل السيرفر على منفذ 5000 (يمكن تغيير المنفذ)
    app.run(debug=True, host='0.0.0.0', port=5000)