
[app]

title = Kasir Sederhana
package.name = kasirsederhana
package.domain = org.tugas

source.dir = .
source.include_exts = py

version = 1.0

requirements = python3,kivy==2.3.0

orientation = portrait
fullscreen = 0

# Android configuration
android.api = 33
android.minapi = 21
android.ndk_api = 21

android.archs = arm64-v8a, armeabi-v7a

android.accept_sdk_license = True
android.build_tools_version = 34.0.0
android.ndk = 25b

# Gunakan python-for-android stable
p4a.branch = master

# Build tools sudah dipasang manual melalui workflow
android.skip_update = True

# Jangan tambahkan permission yang tidak diperlukan


[buildozer]

log_level = 2
warn_on_root = 1
