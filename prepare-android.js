// يعدّل AndroidManifest.xml: لوحة المفاتيح تصغّر الصفحة (adjustResize) ليبقى مكان الكتابة ظاهرا
const fs = require("fs");
const path = "android/app/src/main/AndroidManifest.xml";
let s = fs.readFileSync(path, "utf8");

if (/android:windowSoftInputMode="[^"]*"/.test(s)) {
  s = s.replace(/android:windowSoftInputMode="[^"]*"/, 'android:windowSoftInputMode="adjustResize"');
} else {
  s = s.replace("<activity", '<activity android:windowSoftInputMode="adjustResize"');
}

fs.writeFileSync(path, s);
console.log("AndroidManifest patched");
