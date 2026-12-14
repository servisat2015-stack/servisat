a[app]

# (str) Title of your application
title = Servisat

# (str) Package name
package.name = servisat

# (str) Package domain (needed for android/ios packaging)
package.domain = org.servisat

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,ttf,ico,pyw

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
requirements = python3,kivy

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (list) Supported orientations
# (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY

#
# OSX Specific
#

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (string) Presplash background color (for android toolchain)
# ios.presplash.background_color = #FFFFFF

# (list) Permissions
# (eg. INTERNET, CAMERA, WRITE_EXTERNAL_STORAGE)
android.permissions = INTERNET

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (int) Android SDK version to use
#android.sdk = 20

# (str) Android NDK version to use
#android.ndk = 25b

# (int) Android NDK API to use. This is the minimum API you want your NDK compiled against.
#android.ndk_api = 21

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android build tools version to use
android.build_tools = 34.0.0

# (bool) If True, then automatically accept SDK license
android.accept_sdk_license = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (list) Pattern to match at the end of the package name
# can be used to implement multiple versions of the same application
#android.add_aars =

# (list) Gradle dependencies to add
#android.gradle_dependencies =

# (list) add java compile options
# this can be necessary if you have some Java code
#android.add_java_compile_options =

# (list) python modules to add to android project
#android.add_src =

# (list) Android application meta-data to set (key=value format)
#android.meta_data =

# (list) Android library project to add (will be passed the --add-library option to buildozer)
#android.add_libs_armeabi_v7a = libs/android/*.so
#android.add_libs_arm64_v8a = libs/android/*.so
#android.add_libs_x86 = libs/android/*.so
#android.add_libs_x86_64 = libs/android/*.so

# (bool) XML file for custom layout
#android.presplash_manifest_layout =

# (bool) Skip button pressed on presplash
#android.presplash_use_rotation = True

# (str) Python for android branch to use, defaults to master
#p4a.branch = master

# (str) p4a local recipes directory
#p4a.local_recipes =

# (str) p4a hook for custom build steps
#p4a.hook =

# (bool) Bootstrap to use for android packaging
#p4a.bootstrap = sdl2

# (int) port number to specify an explicit port to send logs to
#android.logcat_port = 5009

# (str) Used to override the default python buildozer uses to compile
# (str) for example: /usr/bin/python3
#p4a.python_host =

# (str) Used to override the default python for android uses to compile
#p4a.python_target =

# (str) Default arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a, armeabi-v7a

# (bool) enables Android auto backup feature (Android API >= 23)
android.allow_backup = True

# (str) GNU strip binary, if not specified use default from NDK
#android.strip =

# (bool) if True, then skip update check in virtualenv (useful for offline builds)
#android.skip_update = False

# (list) Path to custom keystore
#android.release_keystore =

# (str) Release keystore alias
#android.release_keystore_alias =

# (str) Release keystore password
#android.release_keystore_pass =

# (str) Release key password
#android.release_key_pass =

# (str) The format used to package the app for release mode (aab or apk or aar).
android.release_artifact = apk

# (str) The format used to package the app for debug mode (aab or apk or aar).
android.debug_artifact = apk

#
# iOS specific
#

# (str) Path to a custom xcode project
#ios.codesign.debug =

# (str) Path to a custom xcode project
#ios.codesign.release =


[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if run as root (only applicable for Linux)
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
#build.dir = ./.buildozer

# (str) Path to build output (i.e. whl, apk, aab) storage
#bin.dir = ./bin
