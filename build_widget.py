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
rootProject.name = "PianteTrackerWidget"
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
    namespace = "com.pixel.planttracker"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.pixel.planttracker"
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
    implementation("androidx.recyclerview:recyclerview:1.3.2")
    implementation("com.google.android.material:material:1.11.0")
}
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" />

    <application
        android:allowBackup="true"
        android:label="Piante Tracker"
        android:supportsRtl="true"
        android:theme="@style/Theme.Material3.DayNight.NoActionBar">

        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <receiver
            android:name=".PlantWidgetProvider"
            android:exported="true"
            android:label="Annaffiatura Piante">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
                <action android:name="com.pixel.planttracker.ACTION_RESET_PLANT" />
                <action android:name="com.pixel.planttracker.ACTION_DAILY_TICK" />
                <action android:name="android.intent.action.BOOT_COMPLETED" />
            </intent-filter>
            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/plant_widget_info" />
        </receiver>

        <service
            android:name=".PlantWidgetService"
            android:permission="android.permission.BIND_REMOTEVIEWS"
            android:exported="false" />
    </application>
</manifest>
""",

    "app/src/main/res/xml/plant_widget_info.xml": """<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="250dp"
    android:minHeight="110dp"
    android:targetCellWidth="4"
    android:targetCellHeight="2"
    android:resizeMode="horizontal|vertical"
    android:updatePeriodMillis="0"
    android:initialLayout="@layout/widget_plants"
    android:widgetCategory="home_screen" />
""",

    "app/src/main/res/drawable/bg_glass_container.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#C8F7F4EE" />
    <stroke
        android:width="1dp"
        android:color="#88FFFFFF" />
    <corners android:radius="26dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_plant_row.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#B3FFFFFF" />
    <stroke
        android:width="1dp"
        android:color="#70FFFFFF" />
    <corners android:radius="18dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_days_badge.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#8CE8EFEA" />
    <corners android:radius="100dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_reset_btn.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#2E5B78" />
    <corners android:radius="100dp" />
</shape>
""",

    "app/src/main/res/layout/widget_plants.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_glass_container"
    android:orientation="vertical"
    android:padding="12dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center_vertical"
        android:orientation="horizontal"
        android:paddingBottom="8dp">

        <TextView
            android:id="@+id/tv_widget_title"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:text="ANNAFFIATURA PIANTE"
            android:textColor="#1F2421"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.05" />

        <TextView
            android:id="@+id/tv_last_sync"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Aggiornato: 3:00"
            android:textColor="#555E58"
            android:textSize="10sp" />
    </LinearLayout>

    <ListView
        android:id="@+id/lv_plants"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:divider="@android:color/transparent"
        android:dividerHeight="6dp"
        android:scrollbars="none" />
</LinearLayout>
""",

    "app/src/main/res/layout/widget_plant_item.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/row_container"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:background="@drawable/bg_plant_row"
    android:gravity="center_vertical"
    android:orientation="horizontal"
    android:paddingHorizontal="12dp"
    android:paddingVertical="8dp">

    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_weight="1"
        android:orientation="vertical">

        <TextView
            android:id="@+id/tv_plant_name"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:maxLines="1"
            android:ellipsize="end"
            android:text="Pianta"
            android:textColor="#171B18"
            android:textSize="13sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/tv_days_badge"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="3dp"
            android:background="@drawable/bg_days_badge"
            android:paddingHorizontal="8dp"
            android:paddingVertical="2dp"
            android:text="Oggi"
            android:textColor="#2E4A3B"
            android:textSize="10sp"
            android:textStyle="bold" />
    </LinearLayout>

    <TextView
        android:id="@+id/btn_reset_plant"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="8dp"
        android:background="@drawable/bg_reset_btn"
        android:paddingHorizontal="12dp"
        android:paddingVertical="6dp"
        android:text="Reset"
        android:textColor="#FFFFFF"
        android:textSize="11sp"
        android:textStyle="bold" />
</LinearLayout>
""",

    "app/src/main/res/layout/activity_main.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#F7F4EE"
    android:orientation="vertical"
    android:padding="16dp">

    <TextView
        android:id="@+id/tv_header_count"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Le mie piante"
        android:textColor="#171B18"
        android:textSize="22sp"
        android:textStyle="bold" />

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="12dp"
        android:layout_marginBottom="12dp"
        android:gravity="center_vertical"
        android:orientation="horizontal">

        <EditText
            android:id="@+id/et_new_plant"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:background="@drawable/bg_plant_row"
            android:hint="Nuova pianta..."
            android:inputType="textCapWords"
            android:paddingHorizontal="14dp"
            android:paddingVertical="10dp"
            android:textColor="#171B18"
            android:textSize="14sp" />

        <Button
            android:id="@+id/btn_add_plant"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="8dp"
            android:backgroundTint="#2E5B78"
            android:text="+ Aggiungi"
            android:textColor="#FFFFFF" />
    </LinearLayout>

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/rv_plants"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1" />
</LinearLayout>
""",

    "app/src/main/res/layout/item_manage_plant.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginBottom="8dp"
    android:background="@drawable/bg_plant_row"
    android:gravity="center_vertical"
    android:orientation="horizontal"
    android:paddingHorizontal="12dp"
    android:paddingVertical="10dp">

    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_weight="1"
        android:orientation="vertical">

        <TextView
            android:id="@+id/tv_item_name"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Pianta"
            android:textColor="#171B18"
            android:textSize="15sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/tv_item_days"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:text="Oggi"
            android:textColor="#555E58"
            android:textSize="12sp" />
    </LinearLayout>

    <ImageButton
        android:id="@+id/btn_up"
        android:layout_width="36dp"
        android:layout_height="36dp"
        android:background="?attr/selectableItemBackgroundBorderless"
        android:contentDescription="Sposta su"
        android:src="@android:drawable/arrow_up_float" />

    <ImageButton
        android:id="@+id/btn_down"
        android:layout_width="36dp"
        android:layout_height="36dp"
        android:background="?attr/selectableItemBackgroundBorderless"
        android:contentDescription="Sposta giù"
        android:src="@android:drawable/arrow_down_float" />

    <ImageButton
        android:id="@+id/btn_rename"
        android:layout_width="36dp"
        android:layout_height="36dp"
        android:background="?attr/selectableItemBackgroundBorderless"
        android:contentDescription="Rinomina"
        android:src="@android:drawable/ic_menu_edit" />

    <ImageButton
        android:id="@+id/btn_delete"
        android:layout_width="36dp"
        android:layout_height="36dp"
        android:background="?attr/selectableItemBackgroundBorderless"
        android:contentDescription="Elimina"
        android:src="@android:drawable/ic_menu_delete" />
</LinearLayout>
""",

    "app/src/main/java/com/pixel/planttracker/PlantStore.kt": """package com.pixel.planttracker

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject
import java.util.Calendar
import java.util.UUID
import java.util.concurrent.TimeUnit

data class PlantItem(
    val id: String,
    var name: String,
    var lastWateredEpochMs: Long
) {
    fun daysSinceWatered(nowMs: Long = System.currentTimeMillis()): Int {
        val startLast = startOfDayMs(lastWateredEpochMs)
        val startNow = startOfDayMs(nowMs)
        val diffMs = (startNow - startLast).coerceAtLeast(0L)
        return TimeUnit.MILLISECONDS.toDays(diffMs).toInt()
    }

    fun formattedCounter(nowMs: Long = System.currentTimeMillis()): String {
        val d = daysSinceWatered(nowMs)
        return when (d) {
            0 -> "Oggi"
            1 -> "1 giorno fa"
            else -> "$d giorni fa"
        }
    }

    companion object {
        fun startOfDayMs(ms: Long): Long {
            return Calendar.getInstance().apply {
                timeInMillis = ms
                set(Calendar.HOUR_OF_DAY, 0)
                set(Calendar.MINUTE, 0)
                set(Calendar.SECOND, 0)
                set(Calendar.MILLISECOND, 0)
            }.timeInMillis
        }
    }
}

object PlantStore {
    private const val PREFS_NAME = "plant_tracker_prefs"
    private const val KEY_PLANTS = "plants_json"
    private const val KEY_INITIALIZED = "initialized"

    fun loadPlants(context: Context): MutableList<PlantItem> {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val raw = prefs.getString(KEY_PLANTS, null)
        if (raw == null && !prefs.getBoolean(KEY_INITIALIZED, false)) {
            val defaults = defaultPlants()
            savePlants(context, defaults, markInitialized = true)
            return defaults
        }
        if (raw.isNullOrEmpty()) return mutableListOf()

        return try {
            val arr = JSONArray(raw)
            val list = mutableListOf<PlantItem>()
            for (i in 0 until arr.length()) {
                val obj = arr.getJSONObject(i)
                list.add(
                    PlantItem(
                        id = obj.optString("id", UUID.randomUUID().toString()),
                        name = obj.optString("name", "Pianta"),
                        lastWateredEpochMs = obj.optLong("lastWatered", System.currentTimeMillis())
                    )
                )
            }
            list
        } catch (_: Exception) {
            mutableListOf()
        }
    }

    fun savePlants(context: Context, plants: List<PlantItem>, markInitialized: Boolean = true) {
        val arr = JSONArray()
        for (p in plants) {
            val obj = JSONObject()
            obj.put("id", p.id)
            obj.put("name", p.name)
            obj.put("lastWatered", p.lastWateredEpochMs)
            arr.put(obj)
        }
        context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
            .edit()
            .putString(KEY_PLANTS, arr.toString())
            .putBoolean(KEY_INITIALIZED, markInitialized)
            .apply()
    }

    fun resetPlantWatering(context: Context, plantId: String): Boolean {
        val list = loadPlants(context)
        val target = list.find { it.id == plantId } ?: return false
        target.lastWateredEpochMs = System.currentTimeMillis()
        savePlants(context, list)
        return true
    }

    private fun defaultPlants(): MutableList<PlantItem> {
        val now = System.currentTimeMillis()
        val day = TimeUnit.DAYS.toMillis(1)
        val names = listOf(
            "Pianta 1", "Pianta 2", "Pianta 3", "Pianta 4", "Pianta 5",
            "Pianta 6", "Pianta 7", "Pianta 8", "Pianta 9", "Pianta 10",
            "Pianta 11", "Pianta 12", "Pianta 13", "Pianta 14", "Pianta 15",
            "Pianta 16", "Pianta 17", "Pianta 18", "Pianta 19", "Pianta 20"
        )
        return names.mapIndexed { idx, label ->
            PlantItem(
                id = UUID.randomUUID().toString(),
                name = label,
                lastWateredEpochMs = now - (idx % 6) * day
            )
        }.toMutableList()
    }
}
""",

    "app/src/main/java/com/pixel/planttracker/PlantWidgetService.kt": """package com.pixel.planttracker

import android.content.Context
import android.content.Intent
import android.widget.RemoteViews
import android.widget.RemoteViewsService

class PlantWidgetService : RemoteViewsService() {
    override fun onGetViewFactory(intent: Intent): RemoteViewsFactory {
        return PlantRemoteViewsFactory(applicationContext)
    }
}

class PlantRemoteViewsFactory(
    private val context: Context
) : RemoteViewsService.RemoteViewsFactory {

    private var items: List<PlantItem> = emptyList()

    override fun onCreate() {
        items = PlantStore.loadPlants(context)
    }

    override fun onDataSetChanged() {
        items = PlantStore.loadPlants(context)
    }

    override fun onDestroy() {
        items = emptyList()
    }

    override fun getCount(): Int = items.size

    override fun getViewAt(position: Int): RemoteViews {
        val rv = RemoteViews(context.packageName, R.layout.widget_plant_item)
        if (position !in items.indices) return rv

        val plant = items[position]
        rv.setTextViewText(R.id.tv_plant_name, plant.name)
        rv.setTextViewText(R.id.tv_days_badge, plant.formattedCounter())

        val fillInIntent = Intent().apply {
            putExtra(PlantWidgetProvider.EXTRA_PLANT_ID, plant.id)
        }
        rv.setOnClickFillInIntent(R.id.btn_reset_plant, fillInIntent)
        rv.setOnClickFillInIntent(R.id.row_container, fillInIntent)
        return rv
    }

    override fun getLoadingView(): RemoteViews? = null

    override fun getViewTypeCount(): Int = 1

    override fun getItemId(position: Int): Long {
        return if (position in items.indices) items[position].id.hashCode().toLong() else position.toLong()
    }

    override fun hasStableIds(): Boolean = true
}
""",

    "app/src/main/java/com/pixel/planttracker/PlantWidgetProvider.kt": """package com.pixel.planttracker

import android.app.AlarmManager
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.widget.RemoteViews
import java.util.Calendar

class PlantWidgetProvider : AppWidgetProvider() {

    companion object {
        const val ACTION_RESET_PLANT = "com.pixel.planttracker.ACTION_RESET_PLANT"
        const val ACTION_DAILY_TICK = "com.pixel.planttracker.ACTION_DAILY_TICK"
        const val EXTRA_PLANT_ID = "extra_plant_id"

        fun updateAllWidgets(context: Context, syncLabel: String = "Aggiornato: 3:00") {
            val manager = AppWidgetManager.getInstance(context)
            val ids = manager.getAppWidgetIds(ComponentName(context, PlantWidgetProvider::class.java))
            for (id in ids) {
                updateWidget(context, manager, id, syncLabel)
            }
            manager.notifyAppWidgetViewDataChanged(ids, R.id.lv_plants)
        }

        fun updateWidget(
            context: Context,
            appWidgetManager: AppWidgetManager,
            appWidgetId: Int,
            syncLabel: String = "Aggiornato: 3:00"
        ) {
            val views = RemoteViews(context.packageName, R.layout.widget_plants)
            views.setTextViewText(R.id.tv_last_sync, syncLabel)

            val appIntent = Intent(context, MainActivity::class.java)
            val appPendingIntent = PendingIntent.getActivity(
                context,
                101,
                appIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            views.setOnClickPendingIntent(R.id.tv_widget_title, appPendingIntent)

            val serviceIntent = Intent(context, PlantWidgetService::class.java).apply {
                putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, appWidgetId)
                data = Uri.parse(toUri(Intent.URI_INTENT_SCHEME))
            }
            views.setRemoteAdapter(R.id.lv_plants, serviceIntent)

            val resetTemplateIntent = Intent(context, PlantWidgetProvider::class.java).apply {
                action = ACTION_RESET_PLANT
            }
            val resetTemplatePending = PendingIntent.getBroadcast(
                context,
                202,
                resetTemplateIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_MUTABLE
            )
            views.setPendingIntentTemplate(R.id.lv_plants, resetTemplatePending)

            appWidgetManager.updateAppWidget(appWidgetId, views)
        }

        fun scheduleDailyThreeAmAlarm(context: Context) {
            val alarmManager = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
            val intent = Intent(context, PlantWidgetProvider::class.java).apply {
                action = ACTION_DAILY_TICK
            }
            val pendingIntent = PendingIntent.getBroadcast(
                context,
                303,
                intent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )

            val target = Calendar.getInstance().apply {
                set(Calendar.HOUR_OF_DAY, 3)
                set(Calendar.MINUTE, 0)
                set(Calendar.SECOND, 0)
                set(Calendar.MILLISECOND, 0)
                if (timeInMillis <= System.currentTimeMillis()) {
                    add(Calendar.DAY_OF_YEAR, 1)
                }
            }

            try {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S && !alarmManager.canScheduleExactAlarms()) {
                    alarmManager.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, target.timeInMillis, pendingIntent)
                } else {
                    alarmManager.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, target.timeInMillis, pendingIntent)
                }
            } catch (_: SecurityException) {
                alarmManager.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, target.timeInMillis, pendingIntent)
            }
        }
    }

    override fun onEnabled(context: Context) {
        super.onEnabled(context)
        scheduleDailyThreeAmAlarm(context)
    }

    override fun onUpdate(context: Context, appWidgetManager: AppWidgetManager, appWidgetIds: IntArray) {
        scheduleDailyThreeAmAlarm(context)
        for (id in appWidgetIds) {
            updateWidget(context, appWidgetManager, id)
        }
        appWidgetManager.notifyAppWidgetViewDataChanged(appWidgetIds, R.id.lv_plants)
    }

    override fun onReceive(context: Context, intent: Intent) {
        super.onReceive(context, intent)
        when (intent.action) {
            ACTION_RESET_PLANT -> {
                val plantId = intent.getStringExtra(EXTRA_PLANT_ID)
                if (!plantId.isNullOrEmpty()) {
                    PlantStore.resetPlantWatering(context, plantId)
                    updateAllWidgets(context)
                }
            }
            ACTION_DAILY_TICK -> {
                scheduleDailyThreeAmAlarm(context)
                updateAllWidgets(context, "Aggiornato: 3:00")
            }
            Intent.ACTION_BOOT_COMPLETED -> {
                scheduleDailyThreeAmAlarm(context)
                updateAllWidgets(context)
            }
        }
    }
}
""",

    "app/src/main/java/com/pixel/planttracker/MainActivity.kt": """package com.pixel.planttracker

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.EditText
import android.widget.ImageButton
import android.widget.TextView
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import java.util.UUID

class MainActivity : AppCompatActivity() {

    private lateinit var tvCount: TextView
    private lateinit var etNewPlant: EditText
    private lateinit var rvPlants: RecyclerView
    private lateinit var adapter: PlantManageAdapter
    private val plants = mutableListOf<PlantItem>()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        PlantWidgetProvider.scheduleDailyThreeAmAlarm(this)

        tvCount = findViewById(R.id.tv_header_count)
        etNewPlant = findViewById(R.id.et_new_plant)
        rvPlants = findViewById(R.id.rv_plants)
        val btnAdd: Button = findViewById(R.id.btn_add_plant)

        plants.clear()
        plants.addAll(PlantStore.loadPlants(this))
        refreshCountHeader()

        adapter = PlantManageAdapter(
            items = plants,
            onMoveUp = { pos ->
                if (pos > 0) {
                    val item = plants.removeAt(pos)
                    plants.add(pos - 1, item)
                    persistAndRefreshWidget()
                    adapter.notifyDataSetChanged()
                }
            },
            onMoveDown = { pos ->
                if (pos < plants.lastIndex) {
                    val item = plants.removeAt(pos)
                    plants.add(pos + 1, item)
                    persistAndRefreshWidget()
                    adapter.notifyDataSetChanged()
                }
            },
            onRename = { pos -> showRenameDialog(pos) },
            onDelete = { pos ->
                plants.removeAt(pos)
                persistAndRefreshWidget()
                adapter.notifyDataSetChanged()
            }
        )

        rvPlants.layoutManager = LinearLayoutManager(this)
        rvPlants.adapter = adapter

        btnAdd.setOnClickListener {
            val name = etNewPlant.text.toString().trim()
            if (name.isNotEmpty()) {
                plants.add(
                    PlantItem(
                        id = UUID.randomUUID().toString(),
                        name = name,
                        lastWateredEpochMs = System.currentTimeMillis()
                    )
                )
                etNewPlant.text.clear()
                persistAndRefreshWidget()
                adapter.notifyItemInserted(plants.lastIndex)
            }
        }
    }

    override fun onResume() {
        super.onResume()
        plants.clear()
        plants.addAll(PlantStore.loadPlants(this))
        refreshCountHeader()
        if (::adapter.isInitialized) {
            adapter.notifyDataSetChanged()
        }
    }

    private fun showRenameDialog(position: Int) {
        val current = plants.getOrNull(position) ?: return
        val input = EditText(this).apply {
            setText(current.name)
            setSelection(current.name.length)
        }
        AlertDialog.Builder(this)
            .setTitle("Rinomina pianta")
            .setView(input)
            .setPositiveButton("Salva") { _, _ ->
                val updated = input.text.toString().trim()
                if (updated.isNotEmpty()) {
                    current.name = updated
                    persistAndRefreshWidget()
                    adapter.notifyItemChanged(position)
                }
            }
            .setNegativeButton("Annulla", null)
            .show()
    }

    private fun persistAndRefreshWidget() {
        PlantStore.savePlants(this, plants)
        refreshCountHeader()
        PlantWidgetProvider.updateAllWidgets(this)
    }

    private fun refreshCountHeader() {
        tvCount.text = "Le mie piante (${plants.size})"
    }

    private class PlantManageAdapter(
        private val items: List<PlantItem>,
        private val onMoveUp: (Int) -> Unit,
        private val onMoveDown: (Int) -> Unit,
        private val onRename: (Int) -> Unit,
        private val onDelete: (Int) -> Unit
    ) : RecyclerView.Adapter<PlantManageAdapter.VH>() {

        class VH(view: View) : RecyclerView.ViewHolder(view) {
            val tvName: TextView = view.findViewById(R.id.tv_item_name)
            val tvDays: TextView = view.findViewById(R.id.tv_item_days)
            val btnUp: ImageButton = view.findViewById(R.id.btn_up)
            val btnDown: ImageButton = view.findViewById(R.id.btn_down)
            val btnRename: ImageButton = view.findViewById(R.id.btn_rename)
            val btnDelete: ImageButton = view.findViewById(R.id.btn_delete)
        }

        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): VH {
            val v = LayoutInflater.from(parent.context).inflate(R.layout.item_manage_plant, parent, false)
            return VH(v)
        }

        override fun onBindViewHolder(holder: VH, position: Int) {
            val item = items[position]
            holder.tvName.text = item.name
            holder.tvDays.text = item.formattedCounter()
            holder.btnUp.setOnClickListener { onMoveUp(position) }
            holder.btnDown.setOnClickListener { onMoveDown(position) }
            holder.btnRename.setOnClickListener { onRename(position) }
            holder.btnDelete.setOnClickListener { onDelete(position) }
        }

        override fun getItemCount(): Int = items.size
    }
}
"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("Progetto Piante Tracker generato con successo.")
