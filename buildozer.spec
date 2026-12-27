[app]

title = TP-Link Controller

package.name = tplinkcontroller

package.domain = org.mina

source.dir = .

source.include_exts = py

version = 1.0

requirements = python3,kivy,requests

orientation = portrait

fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE

android.api = 35

android.minapi = 23

android.archs = arm64-v8a, armeabi-v7a

android.allow_cleartext = True

[buildozer]

log_level = 2

warn_on_root = 1