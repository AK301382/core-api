using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Snapp.Core.Generators;
using Snapp.Core.Interfaces;
using Snapp.Core.Services;
using Snapp.DataAccessLayer.Entites;

namespace Snapp.Site.Controllers
{
    public class HomeController : Controller
    {

        public HomeController()
        {
        }

        public IActionResult Index()
        {
            return RedirectToAction("Register", "Account");
        }

        public IActionResult Demo()
        {
            return View();
        }
    }
}
