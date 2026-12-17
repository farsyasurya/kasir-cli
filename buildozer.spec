[app]
title = Kasir Sederhana
package.name = kasirsederhana
package.domain = org.tugas
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3==3.11.9,hostpython3==3.11.9,kivy==2.3.2
orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.build_tools_version = 34.0.0
android.ndk = 25b
android.skip_update = True

p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
