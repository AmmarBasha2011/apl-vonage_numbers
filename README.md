# مكتبة vonage_numbers للغة APL

مكتبة vonage_numbers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vonage_numbers`.

## التثبيت

```
عمار مكتبة تحميل vonage_numbers
```

أو من داخل مشروعك:

```apl
استورد vonage_numbers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vonage_numbers`، فلازم تكون متسطبة:

```
pip install vonage-numbers
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 20، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوناج_أرقام_رقم_ماناجيمينت_أرقام` | `vonage_numbers.number_management.Numbers` | دالة |
| `فوناج_أرقام_رقم_ماناجيمينت_أرقام_بوي_رقم` | `vonage_numbers.number_management.Numbers.buy_number` | دالة |
| `فوناج_أرقام_رقم_ماناجيمينت_أرقام_حدّث_رقم` | `vonage_numbers.number_management.Numbers.update_number` | دالة |
| `فوناج_أرقام_رقم_ماناجيمينت_أرقام_سيرتش_افيلابل_أرقام` | `vonage_numbers.number_management.Numbers.search_available_numbers` | دالة |
| `فوناج_أرقام_رقم_ماناجيمينت_أرقام_قائمة_ونيد_أرقام` | `vonage_numbers.number_management.Numbers.list_owned_numbers` | دالة |
| `فوناج_أرقام_رقم_ماناجيمينت_أرقام_كانسيل_رقم` | `vonage_numbers.number_management.Numbers.cancel_number` | دالة |
| `فوناج_أرقام_ريسبونسيس_أرقام_ستاتوس` | `vonage_numbers.responses.NumbersStatus` | دالة |
| `فوناج_أرقام_ريسبونسيس_افيلابل_رقم` | `vonage_numbers.responses.AvailableNumber` | دالة |
| `فوناج_أرقام_ريسبونسيس_ونيد_رقم` | `vonage_numbers.responses.OwnedNumber` | دالة |
| `فوناج_أرقام_ريكويستس_حدّث_رقم_بارامس` | `vonage_numbers.requests.UpdateNumberParams` | دالة |
| `فوناج_أرقام_ريكويستس_حدّث_رقم_بارامس_تشيك_فويك_كالباكس` | `vonage_numbers.requests.UpdateNumberParams.check_voice_callbacks` | دالة |
| `فوناج_أرقام_ريكويستس_رقم_بارامس` | `vonage_numbers.requests.NumberParams` | دالة |
| `فوناج_أرقام_ريكويستس_سيرتش_افيلابل_أرقام_صفّي` | `vonage_numbers.requests.SearchAvailableNumbersFilter` | دالة |
| `فوناج_أرقام_ريكويستس_قائمة_أرقام_صفّي` | `vonage_numbers.requests.ListNumbersFilter` | دالة |
| `فوناج_أرقام_ريكويستس_قائمة_أرقام_صفّي_تشيك_سيرتش_باتيرن_يف_باتيرن` | `vonage_numbers.requests.ListNumbersFilter.check_search_pattern_if_pattern` | دالة |
| `فوناج_أرقام_ريكويستس_قائمة_ونيد_أرقام_صفّي` | `vonage_numbers.requests.ListOwnedNumbersFilter` | دالة |
| `فوناج_أرقام_يرورس_أرقام_خطأ` | `vonage_numbers.errors.NumbersError` | دالة |
| `فوناج_أرقام_ينومس_رقم_فيتوريس` | `vonage_numbers.enums.NumberFeatures` | دالة |
| `فوناج_أرقام_ينومس_رقم_نوع` | `vonage_numbers.enums.NumberType` | دالة |
| `فوناج_أرقام_ينومس_فويك_رد_نداء_نوع` | `vonage_numbers.enums.VoiceCallbackType` | دالة |
| `فوناج_أرقام_ينومس_رقم_فيتوريس_MMS` | `vonage_numbers.enums.NumberFeatures.MMS` | ثابت |
| `فوناج_أرقام_ينومس_رقم_فيتوريس_SMS` | `vonage_numbers.enums.NumberFeatures.SMS` | ثابت |
| `فوناج_أرقام_ينومس_رقم_فيتوريس_SMS_MMS` | `vonage_numbers.enums.NumberFeatures.SMS_MMS` | ثابت |
| `فوناج_أرقام_ينومس_رقم_فيتوريس_SMS_VOICE` | `vonage_numbers.enums.NumberFeatures.SMS_VOICE` | ثابت |
| `فوناج_أرقام_ينومس_رقم_فيتوريس_SMS_VOICE_MMS` | `vonage_numbers.enums.NumberFeatures.SMS_VOICE_MMS` | ثابت |
| `فوناج_أرقام_ينومس_رقم_فيتوريس_VOICE` | `vonage_numbers.enums.NumberFeatures.VOICE` | ثابت |
| `فوناج_أرقام_ينومس_رقم_فيتوريس_VOICE_MMS` | `vonage_numbers.enums.NumberFeatures.VOICE_MMS` | ثابت |
| `فوناج_أرقام_ينومس_رقم_نوع_لاندلين` | `vonage_numbers.enums.NumberType.LANDLINE` | ثابت |
| `فوناج_أرقام_ينومس_رقم_نوع_لاندلين_TOLL_FREE` | `vonage_numbers.enums.NumberType.LANDLINE_TOLL_FREE` | ثابت |
| `فوناج_أرقام_ينومس_رقم_نوع_موبيل_LVN` | `vonage_numbers.enums.NumberType.MOBILE_LVN` | ثابت |
| `فوناج_أرقام_ينومس_فويك_رد_نداء_نوع_SIP` | `vonage_numbers.enums.VoiceCallbackType.SIP` | ثابت |
| `فوناج_أرقام_ينومس_فويك_رد_نداء_نوع_TEL` | `vonage_numbers.enums.VoiceCallbackType.TEL` | ثابت |
