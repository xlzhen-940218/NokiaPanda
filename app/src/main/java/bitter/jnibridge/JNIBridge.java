//
// Source code recreated from a .class file by IntelliJ IDEA
// (powered by FernFlower decompiler)
//

package bitter.jnibridge;

import java.lang.reflect.InvocationHandler;
import java.lang.reflect.Method;
import java.lang.reflect.Proxy;

public class JNIBridge {
    static native void delete(long var0);

    static void disableInterfaceProxy(Object var0) {
        ((a) Proxy.getInvocationHandler(var0)).a();
    }

    static native Object invoke(long var0, Class var2, Method var3, Object[] var4);

    static Object newInterfaceProxy(long var0, Class[] var2) {
        return Proxy.newProxyInstance(JNIBridge.class.getClassLoader(), var2, new a(var0));
    }

    private static final class a implements InvocationHandler {
        private Object a = new Object[0];
        private long b;

        public a(long var1) {
            this.b = var1;
        }

        public final void a() {
            // $FF: Couldn't be decompiled
        }

        public final void finalize() {
            Object var2 = this.a;
            synchronized (var2) {
            }

            Throwable var10000;
            label177:
            {
                label176:
                {
                    try {
                        if (this.b == 0L) {
                            break label176;
                        }
                    } catch (Throwable var22) {
                        var10000 = var22;
                        boolean var10001 = false;
                        break label177;
                    }

                    try {
                        JNIBridge.delete(this.b);
                    } catch (Throwable var21) {
                        var10000 = var21;
                        boolean var23 = false;
                        break label177;
                    }
                }

                label168:
                try {
                    return;
                } catch (Throwable var20) {
                    var10000 = var20;
                    boolean var24 = false;
                    break label168;
                }
            }

            while (true) {
                Throwable var1 = var10000;

                try {
                    throw var1;
                } catch (Throwable var19) {
                    var10000 = var19;
                    boolean var25 = false;
                    continue;
                }
            }
        }

        public final Object invoke(Object var1, Method var2, Object[] var3) {
            Object var4 = this.a;
            synchronized (var4) {
            }

            Throwable var10000;
            label242:
            {
                label241:
                {
                    label246:
                    {
                        try {
                            if (this.b != 0L) {
                                break label246;
                            }
                        } catch (Throwable var34) {
                            var10000 = var34;
                            boolean var10001 = false;
                            break label242;
                        }

                        var1 = null;

                        try {
                            break label241;
                        } catch (Throwable var33) {
                            var10000 = var33;
                            boolean var37 = false;
                            break label242;
                        }
                    }

                    try {
                        var1 = JNIBridge.invoke(this.b, var2.getDeclaringClass(), var2, var3);
                    } catch (Throwable var32) {
                        var10000 = var32;
                        boolean var38 = false;
                        break label242;
                    }
                }

                label231:
                try {
                    return var1;
                } catch (Throwable var31) {
                    var10000 = var31;
                    boolean var39 = false;
                    break label231;
                }
            }

            while (true) {
                Throwable var36 = var10000;

                try {
                    throw var36;
                } catch (Throwable var30) {
                    var10000 = var30;
                    boolean var40 = false;
                    continue;
                }
            }
        }
    }
}
