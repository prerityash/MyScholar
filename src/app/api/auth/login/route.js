import { NextResponse } from "next/server";
import { cookies } from "next/headers";
import bcrypt from "bcryptjs";
import prisma from "@/lib/prisma";
import { createSessionToken, COOKIE_NAME } from "@/lib/session";
import { loginSchema, formatZodError } from "@/lib/schemas";

export async function POST(req) {
  try {
    const rawBody = await req.json();

    // Validate request body with Zod
    const validation = loginSchema.safeParse(rawBody);
    if (!validation.success) {
      return NextResponse.json(
        { error: formatZodError(validation.error) },
        { status: 400 }
      );
    }

    const { email, password } = validation.data;

    // Find user by email in Prisma SQLite database
    const user = await prisma.user.findUnique({
      where: { email },
    });

    if (!user) {
      return NextResponse.json(
        { error: "Invalid email or password." },
        { status: 401 }
      );
    }

    // Compare password
    const match = await bcrypt.compare(password, user.password);
    if (!match) {
      return NextResponse.json(
        { error: "Invalid email or password." },
        { status: 401 }
      );
    }

    // Generate encrypted session token
    const token = createSessionToken({ userId: user.id, email: user.email });

    // Set HTTP-only cookie
    const cookieStore = await cookies();
    cookieStore.set(COOKIE_NAME, token, {
      httpOnly: true,
      secure: process.env.NODE_ENV === "production",
      path: "/",
      sameSite: "lax",
      maxAge: 60 * 60 * 24 * 7, // 7 days
    });

    return NextResponse.json({
      success: true,
      user: {
        id: user.id,
        name: user.name,
        email: user.email,
      },
    });
  } catch (error) {
    console.error("Login error:", error);
    const message = error?.message?.includes("P1001")
      ? "Cannot connect to database server. Please verify your DATABASE_URL in Vercel settings."
      : error?.message?.includes("P2021") || error?.message?.includes("does not exist")
      ? "Database table not found. Please ensure database schema is pushed."
      : "Login failed: " + (error?.message || "Please try again.");
    return NextResponse.json(
      { error: message },
      { status: 500 }
    );
  }
}
