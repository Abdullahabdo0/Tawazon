// i18n.js — Bilingual (Arabic / English) translations
// Usage: i18n.t("key") returns the string in the current language.

const TRANSLATIONS = {
  en: {
    // Nav
    nav_dashboard:   "Dashboard",
    nav_employees:   "Employees",
    nav_interventions: "Support & Interventions",
    nav_assessment:  "New Assessment",
    nav_portal:      "Employee Portal",
    nav_logout:      "Logout",
    lang_toggle:     "🌐 العربية",

    // Auth
    auth_portal_title:    "Sign In",
    auth_tab_login:       "Login",
    auth_username:        "Username",
    auth_password:        "Password",
    auth_fullname:        "Full Name",
    auth_btn_login:       "Sign In",

    // Dashboard
    dash_title:           "Executive Analytics Dashboard",
    dash_subtitle:        "Live enterprise workload intelligence & predictive burnout monitoring",
    dash_total:           "Total Employees",
    dash_total_sub:       "Active workforce",
    dash_low:             "Healthy & Balanced",
    dash_medium:          "Moderate Workload",
    dash_high:            "Critical Burnout Risk 🔴",
    dash_kpi_avg_hours:   "Daily Hours Avg",
    dash_kpi_avg_hours_sub:"Benchmark: 8.0h",
    dash_kpi_avg_ot:      "Weekly Overtime Avg",
    dash_kpi_avg_ot_sub:  "Over standard 40h/wk",
    dash_kpi_avg_tasks:   "Avg Active Tasks",
    dash_kpi_avg_tasks_sub:"Concurrent assignments",
    dash_kpi_avg_score:   "Workforce Risk Index",
    dash_kpi_avg_score_sub:"AI composite fatigue index",
    dash_chart_dist:      "Risk Level Distribution",
    dash_chart_bar:       "Employees by Risk Category",
    dash_chart_benchmark: "Workload Benchmark by Risk Group",
    dash_badge_live:      "Live",
    dash_badge_hours_wk:  "Hours / Wk",
    dash_watchlist_title: "🚨 Critical Attention Watchlist",
    dash_watchlist_sub:   "Employees with highest burnout probability requiring immediate workload rebalancing",
    dash_watchlist_empty: "✅ Excellent! No employees currently at critical burnout risk.",
    dash_inspect_watchlist:"Inspect Watchlist ↓",
    dash_ai_insights:     "AI Executive Recommendations",
    dash_col_emp:         "Employee",
    dash_col_score:       "Risk Score",
    dash_col_ot:          "Overtime",
    dash_col_action:      "Action",
    dash_btn_inspect:     "Inspect",
    dash_api_error:       "Could not connect to the API. Make sure the backend is running: uvicorn backend.main:app --reload",

    // Employees
    emp_title:            "👥 Employee Workforce Directory",
    emp_subtitle:         "Comprehensive burnout risk assessment, monitoring and profile management",
    emp_btn_add:          "+ Add New Employee",
    emp_btn_export_csv:   "Export CSV / Excel",
    emp_search:           "Search by Name, Username or Employee ID...",
    emp_filter_all:       "All Risk Levels",
    emp_filter_unassessed:"⚪ Unassessed",
    emp_filter_low:       "🟢 Low Risk",
    emp_filter_med:       "🟡 Medium Risk",
    emp_filter_high:      "🔴 High Risk",
    emp_col_id:           "Employee ID",
    emp_col_name:         "Full Name",
    emp_col_username:     "Username",
    emp_col_gender:       "Gender",
    emp_col_age:          "Age",
    gender_male:          "Male",
    gender_female:        "Female",
    emp_gender_select:    "Select Gender...",
    emp_col_hours:        "Daily Hours",
    emp_col_ot:           "Overtime / Wk",
    emp_col_abs:          "Absences",
    emp_col_tasks:        "Tasks",
    emp_col_score:        "Burnout Score",
    emp_col_level:        "Risk Level",
    emp_col_actions:      "Actions",
    emp_btn_edit:         "Edit",
    emp_btn_delete:       "Delete",
    emp_loading:          "Loading workforce directory...",
    emp_no_data:          "No employees found matching criteria.",
    emp_showing:          "Showing",
    emp_of:               "of",
    emp_employees:        "employees",
    emp_confirm_delete:   "Are you sure you want to permanently delete this employee? This will wipe the account and all assessments.",
    emp_success_add:      "Employee created successfully! The employee will now log in and complete their burnout assessment.",
    emp_success_update:   "Employee profile updated successfully!",
    emp_success_delete:   "Employee deleted successfully.",
    emp_modal_add_title:  "Add New Employee & Create Account",
    emp_modal_creds_hint: "Enter employee credentials (Name, Username, Password, Gender, Age). The employee will log in and fill their burnout assessment themselves.",
    emp_modal_edit_title: "Edit Employee Profile & Workload",
    emp_modal_sec_creds:  "1. Account Credentials (Login Data)",
    emp_modal_sec_work:   "2. Workload & Operational Metrics",
    emp_modal_new_pwd:    "New Password (leave empty to keep current)",
    emp_modal_btn_cancel: "Cancel",
    emp_modal_btn_save:   "Save Changes",
    emp_modal_btn_create: "Create Employee",
    emp_api_error:        "Could not load employee data. Make sure backend is running.",

    // Assessment
    assess_title:         "New Burnout Risk Assessment",
    assess_hours_label:   "Average Daily Hours *",
    assess_hours_hint:    "Range: 4 – 16 hours/day",
    assess_ot_label:      "Overtime Hours / Week *",
    assess_ot_hint:       "Range: 0 – 30 hours/week",
    assess_abs_label:     "Absence Days (last month) *",
    assess_abs_hint:      "Range: 0 – 15 days",
    assess_late_label:    "Late Arrivals (last month) *",
    assess_late_hint:     "Range: 0 – 20 times",
    assess_tasks_label:   "Tasks Assigned *",
    assess_tasks_hint:    "Range: 1 – 60 tasks",
    assess_vac_label:     "Vacation Days (last year) *",
    assess_vac_hint:      "Range: 0 – 30 days",
    assess_fb_label:      "Employee Feedback / Sentiment * (Arabic or English)",
    assess_fb_placeholder:"How does the employee feel about their workload? (Arabic or English)",
    assess_fb_hint:       "Write in Arabic or English — the AI analyzes both languages.",
    assess_quickfill:     "Quick fill:",
    assess_high_ex:       "High Risk Example",
    assess_med_ex:        "Medium Risk Example",
    assess_low_ex:        "Low Risk Example",
    assess_btn:           "Analyze Risk",
    assess_btn_loading:   "Analyzing...",
    assess_result_sub:    "Burnout Risk Score (0 – 100)",
    assess_workload_lbl:  "Workload Probability",
    assess_model_lbl:     "ML Algorithm (Model)",
    assess_sentiment_lbl: "Sentiment Risk",
    assess_reasons_title: "Top Contributing Factors",
    assess_level_low:     "Low Risk",
    assess_level_med:     "Medium Risk",
    assess_level_high:    "High Risk",
    assess_api_err:       "Make sure the backend is running (uvicorn backend.main:app --reload)",
    btn_export_pdf:       "Print PDF Report",
    assess_anonymous_label: "🔒 Confidential & Anonymous Assessment (No identity logging)",
    assess_anonymous_hint:  "Confidential Mode Active: Input data is processed in-memory for diagnostic guidance only and not stored.",
    print_report_title:   "Tawazon AI — Burnout Risk Diagnostic Report",
    print_report_sub:     "Official AI Workplace Health & Risk Analysis",
    portal_chart_title:   "📈 Burnout Risk Score Trend Over Time",

    // Wellness Tips
    wellness_title:       "💡 Personalized Wellness Recommendations",
    wellness_high: [
      "🛑 Immediately request a workload reduction meeting with your manager.",
      "😴 Prioritize 7-9 hours of sleep — it's a professional necessity, not a luxury.",
      "🏖️ Schedule at least 3-5 consecutive vacation days this month.",
      "🧘 Try a 10-minute mindfulness or breathing session daily to lower cortisol.",
      "📵 Set firm 'no-work' hours after your shift — mute work notifications.",
      "🗣️ Consider speaking with an HR counselor or professional therapist.",
    ],
    wellness_medium: [
      "⚡ Prioritize your task list — focus on the top 3 most important tasks each day.",
      "🚶 Take short 5-minute movement breaks every 90 minutes to refresh focus.",
      "📅 Plan a vacation day or long weekend in the coming 2 weeks.",
      "💬 Communicate workload concerns openly with your team or manager.",
      "🎯 Use the Pomodoro technique (25 min focus + 5 min break) to manage tasks.",
    ],
    wellness_low: [
      "✅ Great job maintaining a healthy work-life balance! Keep it up.",
      "🌱 Continue setting personal boundaries around work hours.",
      "🤝 Support a colleague who may be showing signs of stress.",
      "📚 Use your balanced state to invest in learning a new skill.",
    ],

    // Employee Portal
    portal_title:         "Employee Self-Assessment Portal",
    portal_subtitle:      "Enter your name to check your burnout risk assessment",
    portal_name_search_label:  "Your Full Name *",
    portal_name_search_ph:     "e.g. Ahmed Mohamed",
    portal_name_search_hint:   "Enter the name registered with HR.",
    portal_find_btn:      "Find My Record",
    portal_or:            "— or submit a new self-assessment —",
    portal_self_title:    "Self-Assessment Form",
    portal_self_sub:      "Fill in your work details honestly. Results are confidential.",
    portal_emp_name_label: "Your Name (optional)",
    portal_emp_name_ph:   "e.g. Ahmed Mohamed",
    portal_result_title:  "Your Risk Assessment Result",
    portal_result_note:   "This result will be reviewed by HR. It is a support tool — not a final decision.",
    portal_privacy:       "Your data is handled confidentially and used only for HR support purposes.",
    portal_notfound:      "No matching employee found. Please fill the form below manually.",
    portal_found:         "Record found! Your data has been pre-filled.",
    portal_multi_found:   "Multiple records found. Showing the first match.",

    // Interventions (HR Burnout Requests)
    interv_title: "Send Support & Intervention Request",
    interv_subtitle: "Proactively support employees facing burnout with wellness leaves, hour reductions, or rest breaks",
    interv_page_title: "Support & Burnout Interventions",
    interv_page_subtitle: "Proactively rebalance workload, initiate wellness leaves, and track employee responses in real time",
    interv_search_label: "Search & Filter Employees",
    interv_search_ph: "Search by Name, Username or Employee ID...",
    interv_select_or_search: "Search or Select Employee *",
    interv_select_or_search_ph: "Type employee name, username, or ID (e.g. Ahmed, EMP0012)...",
    interv_no_match: "No matching employees found",
    interv_select_emp: "Select Employee *",
    interv_select_emp_ph: "-- Choose an employee (High risk prioritized) --",
    interv_summary_title: "Selected Employee Overview",
    interv_summary_select_prompt: "Select an employee above to preview their operational metrics and burnout status before initiating support.",
    interv_type_label: "Intervention Type *",
    interv_type_leave: "🏖️ Take Leave / Vacation",
    interv_type_hours: "⏱️ Reduce Working Hours",
    interv_type_break: "☕ Take a Break / Rest",
    interv_chips_label: "Quick-Fill Support Templates:",
    interv_chip_leave: "🏖️ 3-Day Wellness Leave",
    interv_chip_hours: "⏱️ Reduce to 6h/day",
    interv_chip_break: "☕ Rest Break & Delegate Tasks",
    interv_template_leave: "We recommend taking a 3-day paid wellness leave to recharge and alleviate acute workload stress.",
    interv_template_hours: "We are temporarily reducing your daily workload to 6 hours and pausing weekly overtime to help restore balance.",
    interv_template_break: "Please take regular rest breaks throughout the day and delegate non-urgent tasks to support team members.",
    interv_details_label: "Supportive Notes & Instructions",
    interv_details_ph: "Write custom supportive guidance, specific hours to reduce, leave duration, or reassurance...",
    interv_btn_send: "Send Support Request",
    interv_sending: "Sending...",
    interv_success: "Intervention request sent successfully to the employee!",
    interv_stat_total: "Total Interventions",
    interv_stat_pending: "Pending Acknowledgement",
    interv_stat_accepted: "Accepted & Confirmed",
    interv_log_title: "📋 Sent Intervention Requests Log",
    interv_log_sub: "Real-time tracking of intervention requests sent to team members",
    interv_filter_all: "All Statuses",
    interv_filter_pending: "⏳ Pending",
    interv_filter_accepted: "✅ Accepted",
    interv_col_emp: "Employee",
    interv_col_type: "Request Type",
    interv_col_details: "Notes / Details",
    interv_col_status: "Status",
    interv_col_date: "Date Sent",
    interv_status_pending: "Pending Employee Acknowledgement",
    interv_status_accepted: "Accepted & Acknowledged ✅",
    interv_no_requests: "No intervention requests found matching criteria.",
    interv_urgent_btn: "Initiate Intervention →",

    // Employee Portal Interventions
    portal_interv_title: "💌 HR Wellness & Support Requests",
    portal_interv_sub: "Supportive interventions and wellness actions initiated by HR for your work-life balance",
    portal_interv_pending_badge: "Pending Action",
    portal_interv_accepted_badge: "Acknowledged",
    portal_interv_badge_pending: "Pending Confirmation",
    portal_interv_badge_accepted: "Confirmed & Received",
    portal_interv_btn_accept: "Acknowledge & Accept Request",
    portal_interv_action_btn: "Confirm & Acknowledge Initiative",
    portal_interv_accepting: "Acknowledging...",
    portal_interv_success_accept: "Thank you! You have acknowledged this wellness request.",
    portal_interv_empty: "No active support requests at this time. You're doing great!",
    refresh: "Refresh",
  },

  ar: {
    // Nav
    nav_dashboard:   "لوحة التحكم",
    nav_employees:   "الموظفين",
    nav_interventions: "الدعم والتدخل",
    nav_assessment:  "تقييم جديد",
    nav_portal:      "بوابة الموظف",
    nav_logout:      "تسجيل الخروج",
    lang_toggle:     "🌐 English",

    // Auth
    auth_portal_title:    "تسجيل الدخول",
    auth_tab_login:       "تسجيل الدخول",
    auth_username:        "اسم المستخدم",
    auth_password:        "كلمة المرور",
    auth_fullname:        "الاسم بالكامل",
    auth_btn_login:       "تسجيل الدخول",

    // Dashboard
    dash_title:           "لوحة التحليلات التنفيذية المتقدمة",
    dash_subtitle:        "مراقبة حية ودقيقة لعبء العمل ومؤشرات الاحتراق الوظيفي بالذكاء الاصطناعي",
    dash_total:           "إجمالي الموظفين",
    dash_total_sub:       "القوى العاملة المسجلة",
    dash_low:             "بيئة صحية ومستقرة",
    dash_medium:          "عبء عمل متوسط",
    dash_high:            "خطر احتراق مرتفع 🔴",
    dash_kpi_avg_hours:   "متوسط ساعات العمل اليومية",
    dash_kpi_avg_hours_sub:"المعيار: 8.0 ساعات/يوم",
    dash_kpi_avg_ot:      "متوسط الساعات الإضافية أسبوعياً",
    dash_kpi_avg_ot_sub:  "فوق المعدل القياسي 40 ساعة/أسبوع",
    dash_kpi_avg_tasks:   "متوسط المهام المسندة",
    dash_kpi_avg_tasks_sub:"المهام النشطة المتزامنة",
    dash_kpi_avg_score:   "مؤشر المخاطر العام للمؤسسة",
    dash_kpi_avg_score_sub:"مؤشر الإجهاد المركب بالذكاء الاصطناعي",
    dash_chart_dist:      "توزيع مستويات الخطر",
    dash_chart_bar:       "عدد الموظفين حسب فئة الخطر",
    dash_chart_benchmark: "مقارنة أعباء العمل ومؤشرات الإجهاد",
    dash_badge_live:      "مباشر",
    dash_badge_hours_wk:  "ساعة / أسبوع",
    dash_watchlist_title: "🚨 قائمة المتابعة الفورية (أعلى الموظفين عرضة للاحتراق)",
    dash_watchlist_sub:   "موظفون بحاجة لتدخل وتخفيف أعباء فوري من إدارة الموارد البشرية",
    dash_watchlist_empty: "✅ ممتاز! لا يوجد موظفون في منطقة الخطر الحرج حالياً.",
    dash_inspect_watchlist:"فحص قائمة المتابعة ↓",
    dash_ai_insights:     "توصيات الذكاء الاصطناعي التنفيذية",
    dash_col_emp:         "الموظف",
    dash_col_score:       "مؤشر الخطر",
    dash_col_ot:          "الإضافي",
    dash_col_action:      "إجراء",
    dash_btn_inspect:     "فحص وتعديل",
    dash_api_error:       "تعذّر الاتصال بالـ API. تأكد من تشغيل الباك إند: uvicorn backend.main:app --reload",

    // Employees
    emp_title:            "👥 دليل وإدارة شؤون الموظفين",
    emp_subtitle:         "مراقبة مستمرة، تعديل بيانات، وتقييم ذكي لمستوى الاحتراق الوظيفي لكل موظف",
    emp_btn_add:          "+ إضافة موظف جديد",
    emp_btn_export_csv:   "تصدير كملف CSV / Excel",
    emp_search:           "ابحث بالاسم، اسم المستخدم أو الرقم الوظيفي...",
    emp_filter_all:       "جميع مستويات الخطر",
    emp_filter_unassessed:"⚪ لم يقيّم بعد",
    emp_filter_low:       "🟢 خطر منخفض",
    emp_filter_med:       "🟡 خطر متوسط",
    emp_filter_high:      "🔴 خطر مرتفع",
    emp_col_id:           "الرقم الوظيفي",
    emp_col_name:         "الاسم بالكامل",
    emp_col_username:     "اسم المستخدم",
    emp_col_gender:       "الجنس",
    emp_col_age:          "العمر",
    gender_male:          "ذكر",
    gender_female:        "أنثى",
    emp_gender_select:    "اختر الجنس...",
    emp_col_hours:        "ساعات/يوم",
    emp_col_ot:           "إضافي/أسبوع",
    emp_col_abs:          "الغياب",
    emp_col_tasks:        "المهام",
    emp_col_score:        "مؤشر الخطر",
    emp_col_level:        "المستوى",
    emp_col_actions:      "الإجراءات",
    emp_btn_edit:         "تعديل",
    emp_btn_delete:       "حذف",
    emp_loading:          "جارٍ تحميل بيانات الموظفين...",
    emp_no_data:          "لا توجد نتائج مطابقة لبحثك.",
    emp_showing:          "عرض",
    emp_of:               "من أصل",
    emp_employees:        "موظف",
    emp_confirm_delete:   "هل أنت متأكد من حذف هذا الموظف نهائياً؟ سيتم مسح حسابه وسجلاته بالكامل.",
    emp_success_add:      "تم إنشاء حساب الموظف بنجاح! يمكن للموظف الآن تسجيل الدخول وملء تقييم الإرهاق بنفسه.",
    emp_success_update:   "تم تحديث بيانات الموظف بنجاح!",
    emp_success_delete:   "تم حذف الموظف وجميع سجلاته بنجاح.",
    emp_modal_add_title:  "إضافة موظف جديد وإنشاء حسابه",
    emp_modal_creds_hint: "أدخل بيانات حساب الموظف (الاسم، اسم المستخدم، كلمة المرور، الجنس، العمر). سيسجل الموظف دخوله بهذا الحساب لملء تقييم الإرهاق الخاص به بنفسه.",
    emp_modal_edit_title: "تعديل بيانات وساعات عمل الموظف",
    emp_modal_sec_creds:  "1. بيانات الحساب وتسجيل الدخول",
    emp_modal_sec_work:   "2. مؤشرات ساعات العمل وسجل الأداء",
    emp_modal_new_pwd:    "كلمة المرور الجديدة (اتركها فارغة للإبقاء على الحالية)",
    emp_modal_btn_cancel: "إلغاء",
    emp_modal_btn_save:   "حفظ التعديلات",
    emp_modal_btn_create: "إنشاء وإضافة الموظف",
    emp_api_error:        "تعذّر تحميل البيانات. تأكد من تشغيل الباك إند.",

    // Assessment
    assess_title:         "تقييم جديد لخطر الإرهاق الوظيفي",
    assess_hours_label:   "متوسط ساعات العمل اليومية *",
    assess_hours_hint:    "المدى: 4 – 16 ساعة/يوم",
    assess_ot_label:      "ساعات الأوفرتايم الأسبوعية *",
    assess_ot_hint:       "المدى: 0 – 30 ساعة/أسبوع",
    assess_abs_label:     "أيام الغياب (الشهر الماضي) *",
    assess_abs_hint:      "المدى: 0 – 15 يوم",
    assess_late_label:    "مرات التأخير (الشهر الماضي) *",
    assess_late_hint:     "المدى: 0 – 20 مرة",
    assess_tasks_label:   "عدد المهام المسندة *",
    assess_tasks_hint:    "المدى: 1 – 60 مهمة",
    assess_vac_label:     "أيام الإجازة (السنة الماضية) *",
    assess_vac_hint:      "المدى: 0 – 30 يوم",
    assess_fb_label:      "ملاحظات الموظف * (بالعربية أو الإنجليزية)",
    assess_fb_placeholder:"اكتب شعور الموظف تجاه ضغط العمل (عربي أو إنجليزي)",
    assess_fb_hint:       "يمكنك الكتابة بالعربية أو الإنجليزية — النظام يحلل اللغتين.",
    assess_quickfill:     "أمثلة سريعة:",
    assess_high_ex:       "مثال خطر مرتفع",
    assess_med_ex:        "مثال خطر متوسط",
    assess_low_ex:        "مثال خطر منخفض",
    assess_btn:           "تحليل الخطر",
    assess_btn_loading:   "جارٍ التحليل...",
    assess_result_sub:    "درجة خطر الإرهاق (0 – 100)",
    assess_workload_lbl:  "احتمالية الإرهاق (عبء العمل)",
    assess_sentiment_lbl: "خطر المشاعر",
    assess_reasons_title: "أبرز العوامل المؤثرة",
    assess_level_low:     "خطر منخفض",
    assess_level_med:     "خطر متوسط",
    assess_level_high:    "خطر مرتفع",
    assess_api_err:       "تأكد من تشغيل الباك إند (uvicorn backend.main:app --reload)",
    btn_export_pdf:       "طباعة تقرير PDF",
    assess_anonymous_label: "🔒 تقييم سري بدون حفظ هوية (حماية الخصوصية)",
    assess_anonymous_hint:  "الوضع السري مفعّل: البيانات تُعالج للتنبؤ اللحظي فقط ولن تُسجل في السجلات العلنية.",
    print_report_title:   "منصة توازن (Tawazon) — تقرير تشخيص خطر الاحتراق الوظيفي",
    print_report_sub:     "تقرير ذكاء اصطناعي معتمد لتقييم الصحة المهنية واستدامة العمل",
    portal_chart_title:   "📈 مسار وتطور مؤشر الإرهاق عبر التقييمات",

    // Wellness Tips
    wellness_title:       "💡 توصيات العافية الوظيفية الشخصية",
    wellness_high: [
      "🛑 اطلب اجتماعاً عاجلاً مع مديرك لمراجعة حجم المهام وتخفيفه فوراً.",
      "😴 اجعل النوم 7-9 ساعات أولوية قصوى — فهو ضرورة مهنية وليس رفاهية.",
      "🏖️ خطط لإجازة لا تقل عن 3-5 أيام متتالية خلال هذا الشهر.",
      "🧘 مارس تمارين التنفس أو التأمل 10 دقائق يومياً لتخفيف التوتر.",
      "📵 ضع حدوداً واضحة لساعات العمل — أغلق الإشعارات بعد نهاية الدوام.",
      "🗣️ تحدث بصراحة مع مختص موارد بشرية أو معالج نفسي متخصص.",
    ],
    wellness_medium: [
      "⚡ حدد أولوياتك اليومية — ركز على أهم 3 مهام فقط كل يوم.",
      "🚶 خذ استراحة قصيرة 5 دقائق كل 90 دقيقة لتجديد تركيزك.",
      "📅 خطط ليوم إجازة أو عطلة طويلة في الأسبوعين القادمين.",
      "💬 ناقش همومك وضغوط العمل بصراحة مع فريقك أو مديرك.",
      "🎯 جرب تقنية البومودورو (25 دقيقة تركيز + 5 دقائق راحة) لإدارة المهام.",
    ],
    wellness_low: [
      "✅ أنت في وضع ممتاز! استمر في الحفاظ على التوازن الصحي الحالي.",
      "🌱 تمسك بالحدود الشخصية لساعات العمل وعدم تجاوزها.",
      "🤝 ساعد زميلاً قد يعاني من ضغوط — الدعم المتبادل يقوي الفريق.",
      "📚 استثمر هدوءك النفسي في تطوير مهارة جديدة أو دورة تدريبية.",
    ],

    // Employee Portal
    portal_title:         "بوابة التقييم الذاتي للموظف",
    portal_subtitle:      "أدخل اسمك للاطلاع على مستوى خطر الإرهاق الوظيفي لديك",
    portal_name_search_label:  "اسمك الكامل *",
    portal_name_search_ph:     "مثال: أحمد محمد",
    portal_name_search_hint:   "أدخل الاسم المسجّل لدى الموارد البشرية.",
    portal_find_btn:      "البحث عن سجلي",
    portal_or:            "— أو أكمل التقييم الذاتي أدناه —",
    portal_self_title:    "نموذج التقييم الذاتي",
    portal_self_sub:      "أجب بصدق — النتائج سرية ولن تُشارَك إلا مع HR.",
    portal_emp_name_label: "اسمك (اختياري)",
    portal_emp_name_ph:   "مثال: أحمد محمد",
    portal_result_title:  "نتيجة تقييم الخطر الخاص بك",
    portal_result_note:   "هذه النتيجة ستُراجَع من HR. هي أداة دعم وليست قراراً نهائياً.",
    portal_privacy:       "بياناتك تُعالَج بسرية تامة وتُستخدم فقط لأغراض دعم الموارد البشرية.",
    portal_notfound:      "لم يُعثر على اسمك. يرجى ملء النموذج يدوياً أدناه.",
    portal_found:         "تم العثور على سجلك! تم تعبئة بياناتك تلقائياً.",
    portal_multi_found:   "تم العثور على أكثر من سجل. يتم عرض أول نتيجة مطابقة.",

    // Interventions (HR Burnout Requests)
    interv_title: "إرسال طلب دعم وتدخل وقائي (HR)",
    interv_subtitle: "تقديم الدعم الاستباقي للموظفين الأكثر عرضة للاحتراق عبر منح إجازات، تخفيف ساعات العمل، أو فترات استجمام",
    interv_page_title: "الدعم والتدخل الوقائي ضد الاحتراق",
    interv_page_subtitle: "إجراءات استباقية لإعادة موازنة أعباء العمل ومنح إجازات استجمام وتتبع استجابات الموظفين مباشرة",
    interv_search_label: "بحث وتصفية الموظفين",
    interv_search_ph: "ابحث بالاسم، اسم المستخدم، أو الرقم الوظيفي...",
    interv_select_or_search: "اختر أو ابحث عن الموظف *",
    interv_select_or_search_ph: "اكتب اسم الموظف، اسم المستخدم، أو الرقم الوظيفي...",
    interv_no_match: "لا يوجد موظف مطابق للبحث",
    interv_select_emp: "اختر الموظف *",
    interv_select_emp_ph: "-- اختر موظفاً (يتم تمييز ذوي الخطر المرتفع) --",
    interv_summary_title: "ملخص ملف الموظف المختار",
    interv_summary_select_prompt: "اختر موظفاً من القائمة أعلاه لمعاينة مؤشرات عمله ومستوى الإجهاد قبل إرسال مبادرة الدعم.",
    interv_type_label: "نوع التدخل / الدعم *",
    interv_type_leave: "🏖️ أخذ إجازة / استراحة سنوية",
    interv_type_hours: "⏱️ تخفيف ساعات العمل اليومية",
    interv_type_break: "☕ استراحة واستجمام مؤقت",
    interv_chips_label: "نماذج دعم سريعة التعبئة:",
    interv_chip_leave: "🏖️ إجازة استجمام 3 أيام",
    interv_chip_hours: "⏱️ تخفيض الساعات لـ 6 يومياً",
    interv_chip_break: "☕ استراحة وتفويض مهام",
    interv_template_leave: "نوصي بأخذ إجازة استجمام مدفوعة لمدة 3 أيام لتجديد طاقتك وتخفيف ضغوط العمل المتراكمة.",
    interv_template_hours: "تم تعديل ساعات عملك لتقليل ساعات العمل اليومية إلى 6 ساعات وإيقاف الساعات الإضافية مؤقتاً لاستعادة التوازن.",
    interv_template_break: "يرجى أخذ فترات راحة منتظمة على مدار اليوم وتفويض بعض المهام غير العاجلة لفريق الدعم لتخفيف العبء.",
    interv_details_label: "الملاحظات والتوجيهات الداعمة",
    interv_details_ph: "اكتب رسالة دعم مخصصة، ساعات العمل المقترحة للتخفيض، أو تفاصيل الإجازة...",
    interv_btn_send: "إرسال طلب الدعم",
    interv_sending: "جاري الإرسال...",
    interv_success: "تم إرسال طلب التدخل بنجاح إلى حساب الموظف!",
    interv_stat_total: "إجمالي المبادرات",
    interv_stat_pending: "قيد انتظار الرد",
    interv_stat_accepted: "تم التأكيد والاستلام",
    interv_log_title: "📋 سجل طلبات التدخل والدعم المرسلة",
    interv_log_sub: "متابعة مباشرة لجميع طلبات الدعم وحالة استجابة الموظفين لها",
    interv_filter_all: "جميع الحالات",
    interv_filter_pending: "⏳ قيد الانتظار",
    interv_filter_accepted: "✅ تم القبول",
    interv_col_emp: "الموظف",
    interv_col_type: "نوع الطلب",
    interv_col_details: "الملاحظات والتفاصيل",
    interv_col_status: "الحالة",
    interv_col_date: "تاريخ الإرسال",
    interv_status_pending: "قيد انتظار موافقة الموظف",
    interv_status_accepted: "تم القبول والتأكيد ✅",
    interv_no_requests: "لا توجد طلبات تطابق معايير البحث.",
    interv_urgent_btn: "إجراء تدخل وقائي عاجل ←",

    // Employee Portal Interventions
    portal_interv_title: "💌 مبادرات ودعم الموارد البشرية (HR)",
    portal_interv_sub: "مبادرات وخطوات وقائية مقترحة من قسم الموارد البشرية لمساعدتك في تحقيق التوازن الوظيفي",
    portal_interv_pending_badge: "مطلوب تأكيدك",
    portal_interv_accepted_badge: "تم التأكيد",
    portal_interv_badge_pending: "مطلوب تأكيدك",
    portal_interv_badge_accepted: "تم التأكيد والاستلام",
    portal_interv_btn_accept: "تأكيد واستلام المبادرة",
    portal_interv_action_btn: "تأكيد واستلام المبادرة",
    portal_interv_accepting: "جاري التأكيد...",
    portal_interv_success_accept: "شكراً لك! تم تأكيد استلام مبادرة الدعم وإشعار الـ HR بنجاح.",
    portal_interv_empty: "لا توجد مبادرات دعم نشطة حالياً. استمر في الحفاظ على توازنك الصحي!",
    refresh: "تحديث",
  }
};

// ── Language state ──────────────────────────────────────────
let currentLang = localStorage.getItem("wp_lang") || "en";

const REASON_TRANSLATIONS = {
  ar: {
    "High daily working hours": "ساعات عمل يومية مرتفعة",
    "Excessive overtime hours": "ساعات إضافية مفرطة أسبوعياً",
    "Frequent absences": "تكرار أيام الغياب شهرياً",
    "Repeated late arrivals": "تكرار مرات التأخير",
    "High task load": "عبء مهام وتكليفات مرتفع",
    "Insufficient vacation days": "رصيد إجازات غير كافٍ",
  }
};

const i18n = {
  t(key) {
    return TRANSLATIONS[currentLang][key] || TRANSLATIONS["en"][key] || key;
  },
  translateReason(reason) {
    if (currentLang === "ar" && REASON_TRANSLATIONS.ar[reason]) {
      return REASON_TRANSLATIONS.ar[reason];
    }
    return reason;
  },
  lang() { return currentLang; },
  toggle() {
    currentLang = currentLang === "en" ? "ar" : "en";
    localStorage.setItem("wp_lang", currentLang);
    applyLanguage();
  },
  set(lang) {
    currentLang = lang;
    localStorage.setItem("wp_lang", lang);
    applyLanguage();
  }
};

/** Apply language to the document: set dir, update all [data-i18n] elements */
function applyLanguage() {
  const isAr = currentLang === "ar";
  document.documentElement.lang = currentLang;
  document.body.dir = isAr ? "rtl" : "ltr";

  // Update all elements with data-i18n attribute
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.getAttribute("data-i18n");
    const val = i18n.t(key);
    if (el.tagName === "INPUT" || el.tagName === "TEXTAREA") {
      el.placeholder = val;
    } else {
      el.textContent = val;
    }
  });

  // Update placeholder-only elements
  document.querySelectorAll("[data-i18n-ph]").forEach(el => {
    el.placeholder = i18n.t(el.getAttribute("data-i18n-ph"));
  });

  // Update the lang toggle button and logout button text & icons
  const globeIcon = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/><path d="M3.6 9h16.8M3.6 15h16.8M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>';
  const logoutIcon = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>';

  document.querySelectorAll(".lang-btn").forEach(btn => {
    btn.innerHTML = `<span class="nav-btn-icon">${globeIcon}</span><span>${currentLang === "en" ? "العربية" : "English"}</span>`;
  });

  document.querySelectorAll(".btn-nav-logout").forEach(btn => {
    btn.innerHTML = `<span class="nav-btn-icon">${logoutIcon}</span><span>${currentLang === "en" ? "Logout" : "تسجيل الخروج"}</span>`;
  });

  // Dispatch event so page-specific JS can react
  document.dispatchEvent(new CustomEvent("langchange", { detail: currentLang }));
}

// Apply on first load
document.addEventListener("DOMContentLoaded", applyLanguage);
