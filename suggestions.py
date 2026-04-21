
      # Suggested questions shown as chips in the Flutter chatbot UI
      # Bilingual: each question has Arabic + English version

      SUGGESTED_QUESTIONS = {
          "gate": [
              # GPS Check-In
              {
                  "id": "gps_1",
                  "section": "GPS Check-In",
                  "section_icon": "📍",
                  "ar": "إزاي أعمل Check-in؟",
                  "en": "How do I check in?"
              },
              {
                  "id": "gps_2",
                  "section": "GPS Check-In",
                  "section_icon": "📍",
                  "ar": "الـ GPS مش شغال، أعمل إيه؟",
                  "en": "GPS is not working, what do I do?"
              },
              {
                  "id": "gps_3",
                  "section": "GPS Check-In",
                  "section_icon": "📍",
                  "ar": "ظهرلي 'Low accuracy'، أعمل إيه؟",
                  "en": "I see 'Low accuracy', what should I do?"
              },
              {
                  "id": "gps_4",
                  "section": "GPS Check-In",
                  "section_icon": "📍",
                  "ar": "بتقولي إني بعيد عن الحديقة وأنا فيها فعلاً",
                  "en": "It says I'm too far but I'm actually at the zoo"
              },

              # Ticket Scanning
              {
                  "id": "scan_1",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "إزاي أمسح تذكرة صح؟",
                  "en": "How do I scan a ticket correctly?"
              },
              {
                  "id": "scan_2",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "التذكرة بتظهر Already Used، أعمل إيه؟",
                  "en": "Ticket shows Already Used, what do I do?"
              },
              {
                  "id": "scan_3",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "التذكرة Expired، أقول للزائر إيه؟",
                  "en": "Ticket is Expired, what do I tell the visitor?"
              },
              {
                  "id": "scan_4",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "الكاميرا مش شغالة، أعمل إيه؟",
                  "en": "Camera is not working, what do I do?"
              },
              {
                  "id": "scan_5",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "الـ QR مش بيتقرأ، أعمل إيه؟",
                  "en": "QR code won't scan, what do I do?"
              },
              {
                  "id": "scan_6",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "زائر معاه تذكرة بكرة، أسمحله يدخل؟",
                  "en": "Visitor has tomorrow's ticket, can I let them in?"
              },
              {
                  "id": "scan_7",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "إزاي أتعامل مع زائر بيزعق؟",
                  "en": "How do I handle an angry visitor?"
              },
              {
                  "id": "scan_8",
                  "section": "Ticket Scanning",
                  "section_icon": "🎫",
                  "ar": "إزاي أعمل Manual Entry؟",
                  "en": "How do I use Manual Entry?"
              },
              # Refund Processing
              {
                  "id": "refund_1",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "إيه شروط الاسترجاع؟",
                  "en": "What are the refund conditions?"
              },
              {
                  "id": "refund_2",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "إزاي أعمل Refund؟",
                  "en": "How do I process a refund?"
              },
              {
                  "id": "refund_3",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "الرسوم بتاعة الاسترجاع كام؟",
                  "en": "What is the refund fee?"
              },
              {
                  "id": "refund_4",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "زائر جاي يرجع تذكرة من امبارح، ينفع؟",
                  "en": "Visitor wants to refund a ticket from yesterday, is that allowed?"
              },
              {
                  "id": "refund_5",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "زائر عاوز يرجع تذكرة بعد ما دخل، ينفع؟",
                  "en": "Visitor wants a refund after already entering, is that allowed?"
              },
              {
                  "id": "refund_6",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "الـ Refund بيرجع في كام يوم؟",
                  "en": "How many days does the refund take?"
              },
              {
                  "id": "refund_7",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "إيه الأسباب المتاحة للاسترجاع؟",
                  "en": "What refund reasons are available?"
              },
              {
                  "id": "refund_8",
                  "section": "Refund Processing",
                  "section_icon": "💰",
                  "ar": "بعد الساعة 4، ينفع أعمل Refund؟",
                  "en": "Can I process a refund after 4 PM?"
              },
              # Daily Stats
              {
                  "id": "stats_1",
                  "section": "Daily Stats",
                  "section_icon": "📊",
                  "ar": "إزاي أفتح الـ Dashboard؟",
                  "en": "How do I open the Dashboard?"
              },
              {
                  "id": "stats_2",
                  "section": "Daily Stats",
                  "section_icon": "📊",
                  "ar": "إزاي أعمل Export للإحصائيات؟",
                  "en": "How do I export my stats?"
              },
              {
                  "id": "stats_3",
                  "section": "Daily Stats",
                  "section_icon": "📊",
                  "ar": "معدل الخطأ المقبول كام؟",
                  "en": "What is the acceptable error rate?"
              },
              {
                  "id": "stats_4",
                  "section": "Daily Stats",
                  "section_icon": "📊",
                  "ar": "متوسط وقت المسح المثالي كام؟",
                  "en": "What is the ideal average scan time?"
              },
              {
                  "id": "stats_5",
                  "section": "Daily Stats",
                  "section_icon": "📊",
                  "ar": "إزاي أقارن أدائي بالأسبوع اللي فات؟",
                  "en": "How do I compare my performance to last week?"
              },
              # Emergencies
              {
                  "id": "emer_1",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "لقيت طفل تايه، أعمل إيه؟",
                  "en": "I found a lost child, what do I do?"
              },
              {
                  "id": "emer_2",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "إزاي أبعت Lost & Found Alert؟",
                  "en": "How do I send a Lost and Found Alert?"
              },
              {
                  "id": "emer_3",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "التطبيق بيشتغل من غير نت؟",
                  "en": "Does the app work without internet?"
              },
              {
                  "id": "emer_4",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "في زحمة كبيرة، إزاي أتعامل معاها؟",
                  "en": "There is a big crowd, how do I manage it?"
              }
          ],

          "keeper": [
              # Animal Selection (Self-Assignment System)
              {
                  "id": "keep_sel_1",
                  "section": "Animal Selection",
                  "section_icon": "🐾",
                  "ar": "إزاي أختار حيواناتي في بداية الشيفت؟",
                  "en": "How do I choose my animals at shift start?"
              },
              {
                  "id": "keep_sel_2",
                  "section": "Animal Selection",
                  "section_icon": "🐾",
                  "ar": "كام حيوان المفروض آخد؟",
                  "en": "How many animals should I take?"
              },
              {
                  "id": "keep_sel_3",
                  "section": "Animal Selection",
                  "section_icon": "🐾",
                  "ar": "أقدر أغير اختياري بعد التأكيد؟",
                  "en": "Can I change my selection after confirming?"
              },
              {
                  "id": "keep_sel_4",
                  "section": "Animal Selection",
                  "section_icon": "🐾",
                  "ar": "فيه حيوان 🔴 Unassigned، أعمل إيه؟",
                  "en": "There's an Unassigned animal, what do I do?"
              },
              {
                  "id": "keep_sel_5",
                  "section": "Animal Selection",
                  "section_icon": "🐾",
                  "ar": "إيه معنى الألوان على الحيوانات في شاشة الاختيار؟",
                  "en": "What do the colors mean on the animal selection screen?"
              },
              {
                  "id": "keep_sel_6",
                  "section": "Animal Selection",
                  "section_icon": "🐾",
                  "ar": "زميلي غاب، حيواناته هتتوزع إزاي؟",
                  "en": "My colleague is absent, how will their animals be reassigned?"
              },
              # Feeding (Feed Any Animal)
              {
                  "id": "keep_feed_1",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "إزاي أسجل إطعام؟",
                  "en": "How do I log a feeding?"
              },
              {
                  "id": "keep_feed_2",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "الحيوان مكلش، أعمل إيه؟",
                  "en": "The animal didn't eat, what do I do?"
              },
              {
                  "id": "keep_feed_3",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "أقدر أطعم حيوان مش بتاعي؟",
                  "en": "Can I feed an animal that's not mine?"
              },
              {
                  "id": "keep_feed_4",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "الأولوية في قائمة الإطعام إيه معناها؟",
                  "en": "What do the feeding priority levels mean?"
              },
              {
                  "id": "keep_feed_5",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "إيه أنواع الطعام المتاحة؟",
                  "en": "What food types are available?"
              },
              {
                  "id": "keep_feed_6",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "إزاي أشوف سجل إطعام حيوان؟",
                  "en": "How do I view an animal's feeding history?"
              },
              {
                  "id": "keep_feed_7",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "لو طعمت حيوان حد تاني، هيحصل إيه؟",
                  "en": "If I feed another keeper's animal, what happens?"
              },
              {
                  "id": "keep_feed_8",
                  "section": "Feeding",
                  "section_icon": "🍖",
                  "ar": "حيوان معايا مش بياكل من يومين، أعمل إيه؟",
                  "en": "My animal hasn't eaten for two days, what do I do?"
              },
              # Observations
              {
                  "id": "keep_obs_1",
                  "section": "Observations",
                  "section_icon": "📝",
                  "ar": "إزاي أضيف ملاحظة على حيوان؟",
                  "en": "How do I add an observation?"
              },
              {
                  "id": "keep_obs_2",
                  "section": "Observations",
                  "section_icon": "📝",
                  "ar": "إيه الفرق بين Observation و Emergency Report؟",
                  "en": "What's the difference between Observation and Emergency Report?"
              },
              {
                  "id": "keep_obs_3",
                  "section": "Observations",
                  "section_icon": "📝",
                  "ar": "إيه القوالب السريعة؟",
                  "en": "What are the quick templates?"
              },
              # Emergencies
              {
                  "id": "keep_emer_1",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "لقيت حيوان مصاب، أعمل إيه؟",
                  "en": "I found an injured animal, what do I do?"
              },
              {
                  "id": "keep_emer_2",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "لقيت طفل تايه، أعمل إيه؟",
                  "en": "I found a lost child, what do I do?"
              },
              {
                  "id": "keep_emer_3",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "إيه أنواع الطوارئ الموجودة؟",
                  "en": "What emergency types are available?"
              },
              {
                  "id": "keep_emer_4",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "هيحصل إيه بعد ما أبعت بلاغ طوارئ؟",
                  "en": "What happens after I send an emergency report?"
              },
              {
                  "id": "keep_emer_5",
                  "section": "Emergencies",
                  "section_icon": "🚨",
                  "ar": "إيه درجات خطورة الطوارئ؟",
                  "en": "What are the emergency severity levels?"
              },
              # Tasks & Profile
              {
                  "id": "keep_task_1",
                  "section": "Tasks & Profile",
                  "section_icon": "📋",
                  "ar": "إزاي أشوف مهامي اليومية؟",
                  "en": "How do I view my daily tasks?"
              },
              {
                  "id": "keep_task_2",
                  "section": "Tasks & Profile",
                  "section_icon": "📋",
                  "ar": "إزاي أغير اللغة؟",
                  "en": "How do I change the language?"
              },
              {
                  "id": "keep_task_3",
                  "section": "Tasks & Profile",
                  "section_icon": "📋",
                  "ar": "إزاي أشوف إحصائياتي؟",
                  "en": "How do I view my performance stats?"
              },
              # Teamwork & Real-time
              {
                  "id": "keep_team_1",
                  "section": "Teamwork",
                  "section_icon": "🤝",
                  "ar": "إزاي أتعاون مع زملائي في التطبيق؟",
                  "en": "How do I collaborate with my team in the app?"
              },
              {
                  "id": "keep_team_2",
                  "section": "Teamwork",
                  "section_icon": "🤝",
                  "ar": "إزاي أعرف مين من الفريق شغال معايا دلوقتي؟",
                  "en": "How do I see who's on my team right now?"
              },
              {
                  "id": "keep_team_3",
                  "section": "Teamwork",
                  "section_icon": "🤝",
                  "ar": "التطبيق بيتحدث تلقائي ولا لازم أعمل Refresh؟",
                  "en": "Does the app update automatically or do I need to refresh?"
              }
          ]
      }


      def get_suggestions(role: str):
          return SUGGESTED_QUESTIONS.get(role, [])


