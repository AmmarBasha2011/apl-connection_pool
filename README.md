Last updated: 2026-12-06

# مكتبة connection_pool للغة APL

مكتبة connection_pool للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `connection_pool`.

## التثبيت

```
عمار مكتبة تحميل connection_pool
```

أو من داخل مشروعك:

```apl
استورد connection_pool
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `connection_pool`، فلازم تكون متسطبة:

```
pip install connection_pool
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 11، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونيكتيون_بول_تو_كثير_كونيكتيونس` | `connection_pool.TooManyConnections` | دالة |
| `كونيكتيون_بول_غلاف_كونيكتيون` | `connection_pool.WrapperConnection` | دالة |
| `كونيكتيون_بول_غلاف_كونيكتيون_ريسيت` | `connection_pool.WrapperConnection.reset` | دالة |
| `كونيكتيون_بول_غلاف_كونيكتيون_وسينج` | `connection_pool.WrapperConnection.using` | دالة |
| `كونيكتيون_بول_كونيكتيون_بول` | `connection_pool.ConnectionPool` | دالة |
| `كونيكتيون_بول_كونيكتيون_بول_ريليس` | `connection_pool.ConnectionPool.release` | دالة |
| `كونيكتيون_بول_كونيكتيون_بول_عنصر` | `connection_pool.ConnectionPool.item` | دالة |
| `كونيكتيون_بول_مدة_حياة_يكسيديد` | `connection_pool.TtlExceeded` | دالة |
| `كونيكتيون_بول_منتهي` | `connection_pool.Expired` | دالة |
| `كونيكتيون_بول_وساج_يكسيديد` | `connection_pool.UsageExceeded` | دالة |
| `كونيكتيون_بول_يدل_يكسيديد` | `connection_pool.IdleExceeded` | دالة |
