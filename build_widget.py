import os

files = {
    "settings.gradle.kts": """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "BatteryExpressiveWidget"
include(":app")
""",

    "build.gradle.kts": """plugins {
    id("com.android.application") version "8.2.2" apply false
    id("org.jetbrains.kotlin.android") version "1.9.22" apply false
}
""",

    "gradle.properties": """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
""",

    "app/build.gradle.kts": """plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.pixel.batterywidget"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.pixel.batterywidget"
        minSdk = 31
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.12.0")
    implementation("androidx.appcompat:appcompat:1.6.1")
    implementation("com.google.android.material:material:1.11.0")
}
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <application
        android:allowBackup="true"
        android:label="Batteria Widget"
        android:supportsRtl="true"
        android:theme="@style/Theme.Material3.DayNight.NoActionBar">

        <receiver
            android:name=".BatteryWidgetProvider"
            android:exported="true"
            android:label="Temperatura Batteria 2x2">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
                <action android:name="com.pixel.batterywidget.ACTION_REFRESH" />
            </intent-filter>
            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/battery_widget_info" />
        </receiver>
    </application>
</manifest>
""",

    "app/src/main/res/xml/battery_widget_info.xml": """<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="140dp"
    android:minHeight="140dp"
    android:targetCellWidth="2"
    android:targetCellHeight="2"
    android:resizeMode="horizontal|vertical"
    android:updatePeriodMillis="1800000"
    android:initialLayout="@layout/widget_battery"
    android:widgetCategory="home_screen" />
""",

    "app/src/main/res/drawable/bg_widget_container.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#C8F7F4EE" />
    <stroke
        android:width="1dp"
        android:color="#88FFFFFF" />
    <corners android:radius="28dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_pill_refresh.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#B3D8E8DC" />
    <stroke
        android:width="1dp"
        android:color="#70FFFFFF" />
    <corners android:radius="100dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_pill_status.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#B3D8E8DC" />
    <stroke
        android:width="1dp"
        android:color="#70FFFFFF" />
    <corners android:radius="24dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_inner_badge.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#B3F6D8C6" />
    <stroke
        android:width="1dp"
        android:color="#70FFFFFF" />
    <corners android:radius="100dp" />
</shape>
""",

    "app/src/main/res/layout/widget_battery.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_widget_container"
    android:orientation="vertical"
    android:padding="14dp">

    <!-- Top Header -->
    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center_vertical"
        android:orientation="horizontal">

        <TextView
            android:id="@+id/tv_title"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:text="BATTERIA"
            android:textColor="#1C221E"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.06" />

        <TextView
            android:id="@+id/btn_refresh"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:background="@drawable/bg_pill_refresh"
            android:paddingHorizontal="9dp"
            android:paddingVertical="4dp"
            android:text="↻ 12:00"
            android:textColor="#1C221E"
            android:textSize="10sp"
            android:textStyle="bold" />
    </LinearLayout>

    <!-- Center Expressive Gauge Area -->
    <FrameLayout
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:layout_marginVertical="4dp">

        <ImageView
            android:id="@+id/iv_gauge"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:scaleType="fitCenter"
            android:contentDescription="Indicatore temperatura" />

        <LinearLayout
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="center"
            android:gravity="center"
            android:orientation="vertical">

            <TextView
                android:id="@+id/tv_temp_main"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="34.2°C"
                android:textColor="#171C19"
                android:textSize="22sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tv_temp_sub"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="2dp"
                android:background="@drawable/bg_inner_badge"
                android:paddingHorizontal="8dp"
                android:paddingVertical="2dp"
                android:text="34.2°C • Ok"
                android:textColor="#2A332D"
                android:textSize="9sp"
                android:textStyle="bold" />
        </LinearLayout>
    </FrameLayout>

    <!-- Bottom Status Pill (without charge percentage) -->
    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@drawable/bg_pill_status"
        android:gravity="center_vertical"
        android:orientation="horizontal"
        android:paddingHorizontal="12dp"
        android:paddingVertical="7dp">

        <LinearLayout
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:orientation="vertical">

            <TextView
                android:id="@+id/tv_status_val"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Ottimale"
                android:textColor="#171C19"
                android:textSize="13sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Stato"
                android:textColor="#555E58"
                android:textSize="9sp" />
        </LinearLayout>
    </LinearLayout>
</LinearLayout>
""",

    "app/src/main/java/com/pixel/batterywidget/BatteryWidgetProvider.kt": """package com.pixel.batterywidget

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.SweepGradient
import android.os.BatteryManager
import android.widget.RemoteViews
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class BatteryWidgetProvider : AppWidgetProvider() {

    companion object {
        const val ACTION_REFRESH = "com.pixel.batterywidget.ACTION_REFRESH"

        fun updateWidget(context: Context, appWidgetManager: AppWidgetManager, appWidgetId: Int) {
            val batteryStatus: Intent? = IntentFilter(Intent.ACTION_BATTERY_CHANGED).let { ifilter ->
                context.registerReceiver(null, ifilter)
            }

            val rawTemp = batteryStatus?.getIntExtra(BatteryManager.EXTRA_TEMPERATURE, 300) ?: 300
            val tempC = rawTemp / 10.0f

            val (statusLabel, shortStatus) = when {
                tempC < 15.0f -> "Fredda" to "Bassa"
                tempC <= 37.5f -> "Ottimale" to "Ok"
                tempC <= 41.5f -> "Tiepida" to "Calda"
                else -> "Elevata" to "Alta"
            }

            val timeStr = SimpleDateFormat("HH:mm", Locale.getDefault()).format(Date())
            val tempFormatted = String.format(Locale.US, "%.1f°C", tempC)

            val views = RemoteViews(context.packageName, R.layout.widget_battery)
            views.setTextViewText(R.id.tv_temp_main, tempFormatted)
            views.setTextViewText(R.id.tv_temp_sub, "$tempFormatted • $shortStatus")
            views.setTextViewText(R.id.tv_status_val, statusLabel)
            views.setTextViewText(R.id.btn_refresh, "↻ $timeStr")
            views.setImageViewBitmap(R.id.iv_gauge, createExpressiveGaugeBitmap(tempC))

            val refreshIntent = Intent(context, BatteryWidgetProvider::class.java).apply {
                action = ACTION_REFRESH
            }
            val pendingIntent = PendingIntent.getBroadcast(
                context,
                0,
                refreshIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            views.setOnClickPendingIntent(R.id.widget_root, pendingIntent)
            views.setOnClickPendingIntent(R.id.btn_refresh, pendingIntent)

            appWidgetManager.updateAppWidget(appWidgetId, views)
        }

        private fun createExpressiveGaugeBitmap(tempC: Float): Bitmap {
            val size = 360
            val stroke = 34f
            val bmp = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
            val canvas = Canvas(bmp)
            val pad = stroke / 2f + 8f
            val rect = RectF(pad, pad, size - pad, size - pad)
            val corner = 96f

            val trackPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                style = Paint.Style.STROKE
                strokeWidth = stroke
                color = Color.argb(55, 120, 120, 115)
            }
            canvas.drawRoundRect(rect, corner, corner, trackPaint)

            val fraction = ((tempC - 15f) / 30f).coerceIn(0.08f, 1.0f)
            val sweepAngle = 270f * fraction

            val activePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                style = Paint.Style.STROKE
                strokeWidth = stroke
                strokeCap = Paint.Cap.ROUND
                shader = SweepGradient(
                    size / 2f,
                    size / 2f,
                    intArrayOf(
                        Color.parseColor("#6DB388"),
                        Color.parseColor("#E6A15C"),
                        Color.parseColor("#D96B52")
                    ),
                    floatArrayOf(0.0f, 0.55f, 1.0f)
                )
            }

            canvas.save()
            canvas.rotate(135f, size / 2f, size / 2f)
            canvas.drawArc(rect, 0f, sweepAngle, false, activePaint)
            canvas.restore()

            return bmp
        }
    }

    override fun onUpdate(context: Context, appWidgetManager: AppWidgetManager, appWidgetIds: IntArray) {
        for (appWidgetId in appWidgetIds) {
            updateWidget(context, appWidgetManager, appWidgetId)
        }
    }

    override fun onReceive(context: Context, intent: Intent) {
        super.onReceive(context, intent)
        if (intent.action == ACTION_REFRESH || intent.action == AppWidgetManager.ACTION_APPWIDGET_UPDATE) {
            val manager = AppWidgetManager.getInstance(context)
            val ids = manager.getAppWidgetIds(ComponentName(context, BatteryWidgetProvider::class.java))
            for (id in ids) {
                updateWidget(context, manager, id)
            }
        }
    }
}
"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("Widget batteria 2x2 semitrasparente aggiornato.")
