# اختبار الاتصال

![إشعار اختبار الاتصال](../../whats360_order_alerts/static/description/screenshot_test_connection.png)

## إيه هو

زرار في بلوك إعدادات Whats360 بيسأل الـAPI عن الجهاز قبل ما تعتمد عليه. بينادي
`GET /api/v1/instances/status` بالقيم اللي في الفورم، فبيشتغل قبل الحفظ.

## بيعمل إيه

- بيتأكد إن التوكن صالح وإن الـinstance موجود على الحساب.
- بيطلع إشعار أخضر بكود HTTP لما ينجح.
- بيطلع إشعار تحذير بالسبب لما يفشل، وبيفضل على الشاشة لحد ما تقفله.

## الخطوات

1. املأ **Instance ID** و**التوكن**.
2. اضغط **اختبار الاتصال**.
3. اقرأ الإشعار في الركن العلوي.
4. لو نجح، احفظ الإعدادات.

## معاني الإشعارات

| الإشعار | المعنى |
| --- | --- |
| «Connection to the Whats360 API works (HTTP 200)» | التوكن والـinstance مقبولين |
| «Missing Whats360 API token» | حقل التوكن فاضي |
| «Missing Whats360 instance ID» | حقل الـinstance فاضي |
| «Connection failed (ConnectionError)» | السيرفر مش قادر يوصل لرابط الـAPI |
| «HTTP 401 from the Whats360 API» | التوكن غلط أو منتهي |
| «HTTP 404 from the Whats360 API» | الـinstance مش موجود على الحساب |

الاختبار قراءة بس: مابيبعتش أي رسالة ومابيغيّرش حالة الجهاز.

رجوع للـ[الفهرس](../README.md).
