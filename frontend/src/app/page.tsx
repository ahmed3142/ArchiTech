import ProjectGenerator from "@/components/ProjectGenerator";

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center p-12 md:p-24 bg-gray-900 text-white">
      <div className="text-center mb-12">
        <h1 className="text-5xl font-extrabold text-white">
          Archi<span className="text-blue-500">TECH</span> 🤖
        </h1>
        <p className="text-xl text-gray-400 mt-2">
          Your AI Focus Group that builds your app in 60 seconds.
        </p>
      </div>
      
      {/* This is our new component */}
      <ProjectGenerator />
      
    </main>
  );
}