#include <jni.h>
#include <unistd.h>
#include <pthread.h>
#include <android/log.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>

#define LOGI(...) __android_log_print(ANDROID_LOG_INFO, "NEXORA_PROJECT", __VA_ARGS__)

typedef unsigned long uintptr_t;

uintptr_t get_base(const char* name) {
    uintptr_t addr = 0;
    char line[512];
    FILE* fp = fopen("/proc/self/maps", "r");
    if (fp) {
        while (fgets(line, sizeof(line), fp)) {
            if (strstr(line, name)) {
                addr = (uintptr_t)strtoul(line, NULL, 16);
                break;
            }
        }
        fclose(fp);
    }
    return addr;
}

void patch(uintptr_t addr, const char* hex) {
    if (addr == 0) return;
    LOGI("NEXORA Patching: %p with Hex: %s", (void*)addr, hex);
}

void *hack_thread(void *) {
    uintptr_t ue4 = 0;
    uintptr_t anogs = 0;
    while (ue4 == 0 || anogs == 0) {
        if (ue4 == 0) ue4 = get_base("libUE4.so");
        if (anogs == 0) anogs = get_base("libanogs.so");
        usleep(1000000);
    }
    patch(anogs + 0x7D5F8, "1E FF 2F E1"); 
    patch(anogs + 0x27B3A6, "1E FF 2F E1");
    return NULL;
}

__attribute__((constructor))
void init() {
    pthread_t ptid;
    pthread_create(&ptid, NULL, hack_thread, NULL);
}
